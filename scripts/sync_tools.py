#!/usr/bin/env python3
"""Regenerate tools/*.json and README tool tables from official docs (and optionally live MCP).

Default source: https://docs.recordari.ai (Audeo and Mitto MCP pages).

If RECORDARI_API_KEY is set, also calls the hosted MCP convenience GET endpoints
(tools list for the credential) and merges any extra tools or fresher descriptions.
Documented tools are never dropped just because the key lacks a scope.

Writes files only when content changes. Exits 0 with no file changes when
nothing changed; exits non-zero if docs cannot be parsed.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

try:
    from bs4 import BeautifulSoup
except ImportError:
    sys.stderr.write("Missing dependency: pip install beautifulsoup4\n")
    sys.exit(1)

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "recordari-mcp-docs-sync/1.0 (+https://github.com/recordari-labs/recordari-mcp)"

AUDEO_DOCS = "https://docs.recordari.ai/en/guia-api/mcp-server"
MITTO_DOCS = "https://docs.recordari.ai/en/mitto/guia-api/mcp"
AUDEO_MCP = "https://api.recordari.ai/api/v1/mcp"
MITTO_MCP = "https://api.recordari.ai/api/v1/mitto/mcp"

AUDEO_JSON = ROOT / "tools" / "audeo-tools.json"
MITTO_JSON = ROOT / "tools" / "mitto-tools.json"

README_TARGETS = {
    "audeo": [ROOT / "README.md", ROOT / "audeo" / "README.md"],
    "mitto": [ROOT / "README.md", ROOT / "mitto" / "README.md"],
}

TOOL_NAME_RE = re.compile(r"^[a-z][a-z0-9_]{2,}$")


def clean_text(value: str) -> str:
    value = re.sub(r"\s+", " ", value or "").strip()
    value = re.sub(r"\(\s+", "(", value)
    value = re.sub(r"\s+\)", ")", value)
    value = re.sub(r"\s+([.,;:!?])", r"\1", value)
    return value


def first_sentence(value: str) -> str:
    value = clean_text(value)
    if not value:
        return ""
    match = re.match(r"(.+?[.!?])(\s|$)", value)
    if match:
        sentence = match.group(1).strip()
        # Drop a dangling incomplete clause the docs sometimes leave after a period.
        return sentence
    return value.rstrip(":")


def fetch_url(url: str, headers: dict[str, str] | None = None, timeout: int = 30) -> bytes:
    req_headers = {"User-Agent": USER_AGENT, "Accept": "text/html,application/json;q=0.9,*/*;q=0.8"}
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def heading_level(tag) -> int:
    if tag and tag.name and re.fullmatch(r"h[1-6]", tag.name):
        return int(tag.name[1])
    return 0


def nearest_section_title(tag) -> str:
    """Closest preceding section label: h2–h4, or a short paragraph/strong used as a heading."""
    for prev in tag.find_all_previous():
        if prev.name in {"table"}:
            # Stop at the previous table so we do not reuse its section title.
            break
        level = heading_level(prev)
        title = clean_text(prev.get_text(" ", strip=True))
        if not title:
            continue
        if level and 2 <= level <= 4:
            # Skip tool-specific headings like "1. search_meetings - ..."
            if re.match(r"^\d", title) and re.search(r"[a-z][a-z0-9_]{3,}", title):
                continue
            return title
        # Mitto docs use a short bold paragraph ("Prospects and lists") rather than an h3.
        if prev.name in {"p", "strong"} and 2 <= len(title) <= 60 and "\n" not in title:
            if title.lower() in {"tools", "tool", "authentication", "security"}:
                continue
            if prev.name == "p" and not prev.find("strong"):
                # Long explanatory paragraphs are not titles.
                if len(title) > 40 or title.endswith("."):
                    continue
            return title
    return ""


def split_tool_names(cell: str) -> list[str]:
    parts = re.split(r"\s*/\s*", clean_text(cell))
    names = []
    for part in parts:
        # Cells sometimes wrap a name in backticks which bs4 already stripped.
        for token in re.findall(r"[a-z][a-z0-9_]{2,}", part):
            if TOOL_NAME_RE.match(token):
                names.append(token)
    # de-dupe, keep order
    seen = set()
    out = []
    for name in names:
        if name not in seen:
            seen.add(name)
            out.append(name)
    return out


def parse_audeo_docs(html: bytes) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    tools: list[dict] = []
    seen = set()

    def add(name: str, description: str, group: str, scope: str | None, notes: str | None = None):
        if name in seen or not TOOL_NAME_RE.match(name):
            return
        seen.add(name)
        item = {
            "name": name,
            "description": first_sentence(description) or name.replace("_", " "),
            "group": group,
        }
        if scope:
            item["scope"] = scope
        if notes:
            item["notes"] = notes
        tools.append(item)

    # Interaction tools live in a dedicated table.
    for table in soup.find_all("table"):
        rows = table.find_all("tr")
        if not rows:
            continue
        headers = [clean_text(c.get_text(" ", strip=True)).lower() for c in rows[0].find_all(["th", "td"])]
        if headers[:2] != ["tool", "description"]:
            continue
        section = nearest_section_title(table).lower()
        is_interaction = "interaction" in section
        for row in rows[1:]:
            cells = [c.get_text(" ", strip=True) for c in row.find_all(["th", "td"])]
            if len(cells) < 2:
                continue
            for name in split_tool_names(cells[0]):
                notes = "Requires the interactions:read scope." if is_interaction else None
                group = "interactions" if is_interaction else "core"
                scope = "interactions:read" if is_interaction else "meetings:read"
                add(name, cells[1], group, scope, notes)

    # Core tools are documented as headings with a following paragraph.
    for heading in soup.find_all(re.compile(r"^h[1-6]$")):
        codes = [clean_text(c.get_text(strip=True)) for c in heading.find_all("code")]
        tool_names = [c for c in codes if TOOL_NAME_RE.match(c) and not c.startswith("interactions")]
        if not tool_names:
            continue
        para = ""
        for sib in heading.find_all_next():
            if heading_level(sib):
                break
            if sib.name == "p":
                para = sib.get_text(" ", strip=True)
                break
            if sib.name == "table":
                break
        title = clean_text(heading.get_text(" ", strip=True))
        # Use the heading subtitle as a fallback one-liner.
        subtitle = ""
        if " - " in title:
            subtitle = title.split(" - ", 1)[1]
        description = first_sentence(para) or subtitle
        for name in tool_names:
            if name.startswith("get_interaction") or name in {"list_interactions"}:
                add(name, description, "interactions", "interactions:read", "Requires the interactions:read scope.")
            elif name in {"list_calls", "search_calls", "find_calls_by_participant"}:
                add(name, description, "calls", "meetings:read")
            else:
                add(name, description, "meetings", "meetings:read")

    return tools


def parse_mitto_docs(html: bytes) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    tools: list[dict] = []
    seen = set()

    for table in soup.find_all("table"):
        rows = table.find_all("tr")
        if not rows:
            continue
        headers = [clean_text(c.get_text(" ", strip=True)).lower() for c in rows[0].find_all(["th", "td"])]
        if "tool" not in headers or not any(h in {"what it does", "description"} for h in headers):
            continue
        tool_idx = headers.index("tool")
        desc_idx = headers.index("what it does") if "what it does" in headers else headers.index("description")
        scope_idx = headers.index("scope") if "scope" in headers else None
        group = nearest_section_title(table) or "tools"
        group_lower = group.lower()
        if "do-not-contact" in group_lower or "do not contact" in group_lower or "exclusion" in group_lower:
            group = "do-not-contact"
        elif "segment" in group_lower or "discovery" in group_lower:
            group = "segments-and-discovery"
        elif "linkedin" in group_lower:
            group = "linkedin"
        elif "campaign" in group_lower or "inbox" in group_lower:
            group = "campaigns-and-inbox"
        elif "voice" in group_lower:
            group = "voice-agents"
        elif "prospect" in group_lower or "list" in group_lower:
            group = "prospects-and-lists"

        for row in rows[1:]:
            cells = [c.get_text(" ", strip=True) for c in row.find_all(["th", "td"])]
            if len(cells) <= max(tool_idx, desc_idx):
                continue
            names = split_tool_names(cells[tool_idx])
            description = first_sentence(cells[desc_idx])
            scope = clean_text(cells[scope_idx]) if scope_idx is not None and len(cells) > scope_idx else ""
            for name in names:
                if name in seen:
                    continue
                seen.add(name)
                item = {"name": name, "description": description or name.replace("_", " "), "group": group}
                if scope:
                    item["scope"] = scope
                tools.append(item)
    return tools


def extract_live_tools(payload) -> list[dict]:
    tools_raw = None
    if isinstance(payload, dict):
        if isinstance(payload.get("tools"), list):
            tools_raw = payload["tools"]
        elif isinstance(payload.get("result"), dict) and isinstance(payload["result"].get("tools"), list):
            tools_raw = payload["result"]["tools"]
        elif isinstance(payload.get("data"), list):
            tools_raw = payload["data"]
    elif isinstance(payload, list):
        tools_raw = payload
    if not tools_raw:
        return []
    out = []
    for item in tools_raw:
        if not isinstance(item, dict):
            continue
        name = item.get("name") or item.get("tool")
        if not name or not TOOL_NAME_RE.match(str(name)):
            continue
        desc = first_sentence(item.get("description") or item.get("title") or "")
        out.append({"name": str(name), "description": desc})
    return out


def fetch_live_tools(url: str, header_name: str, api_key: str) -> list[dict]:
    raw = fetch_url(url, headers={header_name: api_key, "Accept": "application/json"})
    text = raw.decode("utf-8", "replace").lstrip()
    # Some gateways may wrap JSON in SSE.
    if text.startswith("event:") or "data:" in text[:40]:
        data_lines = [ln[5:].strip() for ln in text.splitlines() if ln.startswith("data:")]
        text = data_lines[-1] if data_lines else text
    payload = json.loads(text)
    return extract_live_tools(payload)


def merge_live(docs_tools: list[dict], live_tools: list[dict], default_group: str) -> list[dict]:
    by_name = {t["name"]: dict(t) for t in docs_tools}
    order = [t["name"] for t in docs_tools]
    for live in live_tools:
        name = live["name"]
        if name in by_name:
            if live.get("description"):
                by_name[name]["description"] = live["description"]
        else:
            order.append(name)
            item = {"name": name, "description": live.get("description") or name.replace("_", " "), "group": default_group}
            item["notes"] = "Present on the live MCP server; not yet listed in the public docs page parsed by this script."
            by_name[name] = item
    return [by_name[name] for name in order]


def catalog(product: str, endpoint: str, source: str, tools: list[dict], origin: str) -> dict:
    return {
        "product": product,
        "endpoint": endpoint,
        "source": source,
        "origin": origin,
        "tool_count": len(tools),
        "tools": tools,
    }


def dump_json(data: dict) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def markdown_table(tools: list[dict], include_scope: bool) -> str:
    if include_scope:
        lines = ["| Tool | Scope | Description |", "| --- | --- | --- |"]
        for tool in tools:
            scope = tool.get("scope") or "—"
            lines.append(f"| `{tool['name']}` | `{scope}` | {tool['description']} |")
    else:
        lines = ["| Tool | Description |", "| --- | --- |"]
        for tool in tools:
            desc = tool["description"]
            if tool.get("notes") and "interactions:read" in tool["notes"]:
                desc = f"{desc} Requires `interactions:read`."
            lines.append(f"| `{tool['name']}` | {desc} |")
    return "\n".join(lines)


def grouped_markdown(tools: list[dict], include_scope: bool, group_titles: dict[str, str]) -> str:
    groups: list[str] = []
    for tool in tools:
        if tool["group"] not in groups:
            groups.append(tool["group"])
    parts = []
    for group in groups:
        title = group_titles.get(group, group.replace("-", " ").title())
        subset = [t for t in tools if t["group"] == group]
        parts.append(f"**{title}**\n\n" + markdown_table(subset, include_scope))
    return "\n\n".join(parts)


AUDEO_GROUP_TITLES = {
    "meetings": "Meetings",
    "calls": "Phone calls",
    "interactions": "Interaction tools (require `interactions:read`)",
    "core": "Core tools",
}
MITTO_GROUP_TITLES = {
    "prospects-and-lists": "Prospects and lists",
    "segments-and-discovery": "Segments and discovery",
    "do-not-contact": "Do-not-contact list",
    "linkedin": "LinkedIn",
    "campaigns-and-inbox": "Campaigns and inbox",
    "voice-agents": "Voice agents",
}


def replace_marker_block(text: str, product: str, body: str) -> str:
    start = f"<!-- tools:{product}:start -->"
    end = f"<!-- tools:{product}:end -->"
    if start not in text or end not in text:
        raise SystemExit(f"Missing {start} / {end} markers in a README")
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    replacement = f"{start}\n\n{body.strip()}\n\n{end}"
    return pattern.sub(replacement, text, count=1)


def write_if_changed(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    old = path.read_text(encoding="utf-8") if path.exists() else None
    if old == content:
        return False
    path.write_text(content, encoding="utf-8")
    return True


def main() -> int:
    print("Fetching official docs…")
    try:
        audeo_html = fetch_url(AUDEO_DOCS)
        mitto_html = fetch_url(MITTO_DOCS)
    except urllib.error.URLError as exc:
        sys.stderr.write(f"Failed to fetch docs: {exc}\n")
        return 1

    audeo_tools = parse_audeo_docs(audeo_html)
    mitto_tools = parse_mitto_docs(mitto_html)
    if len(audeo_tools) < 14:
        sys.stderr.write(f"Parsed too few Audeo tools from docs ({len(audeo_tools)}).\n")
        return 1
    if len(mitto_tools) < 20:
        sys.stderr.write(f"Parsed too few Mitto tools from docs ({len(mitto_tools)}).\n")
        return 1

    origin = "docs"
    api_key = os.environ.get("RECORDARI_API_KEY", "").strip()
    if api_key:
        print("RECORDARI_API_KEY is set; merging live MCP tool lists…")
        try:
            live_audeo = fetch_live_tools(AUDEO_MCP, "X-API-Key", api_key)
            audeo_tools = merge_live(audeo_tools, live_audeo, "meetings")
            print(f"  Audeo live tools: {len(live_audeo)}")
        except Exception as exc:  # noqa: BLE001 — cron should still update from docs
            sys.stderr.write(f"  Warning: Audeo live tools/list failed ({exc}); using docs only.\n")
        try:
            live_mitto = fetch_live_tools(MITTO_MCP, "x-api-key", api_key)
            mitto_tools = merge_live(mitto_tools, live_mitto, "tools")
            print(f"  Mitto live tools: {len(live_mitto)}")
        except Exception as exc:  # noqa: BLE001
            sys.stderr.write(f"  Warning: Mitto live tools/list failed ({exc}); using docs only.\n")
        origin = "docs+mcp"

    audeo_catalog = catalog("audeo", AUDEO_MCP, AUDEO_DOCS, audeo_tools, origin)
    mitto_catalog = catalog("mitto", MITTO_MCP, MITTO_DOCS, mitto_tools, origin)

    changed = []
    if write_if_changed(AUDEO_JSON, dump_json(audeo_catalog)):
        changed.append(str(AUDEO_JSON.relative_to(ROOT)))
    if write_if_changed(MITTO_JSON, dump_json(mitto_catalog)):
        changed.append(str(MITTO_JSON.relative_to(ROOT)))

    audeo_root_table = markdown_table(audeo_tools, include_scope=False)
    audeo_detail_table = grouped_markdown(audeo_tools, include_scope=False, group_titles=AUDEO_GROUP_TITLES)
    mitto_root_table = markdown_table(mitto_tools, include_scope=True)
    mitto_detail_table = grouped_markdown(mitto_tools, include_scope=True, group_titles=MITTO_GROUP_TITLES)

    for path in README_TARGETS["audeo"]:
        text = path.read_text(encoding="utf-8")
        body = audeo_detail_table if path.parent.name == "audeo" else audeo_root_table
        updated = replace_marker_block(text, "audeo", body)
        if write_if_changed(path, updated):
            changed.append(str(path.relative_to(ROOT)))
    # Mitto markers may already have been rewritten in root README if Audeo write happened
    # first and then we re-read.
    for path in README_TARGETS["mitto"]:
        text = path.read_text(encoding="utf-8")
        body = mitto_detail_table if path.parent.name == "mitto" else mitto_root_table
        updated = replace_marker_block(text, "mitto", body)
        if write_if_changed(path, updated):
            rel = str(path.relative_to(ROOT))
            if rel not in changed:
                changed.append(rel)

    print(f"Audeo tools: {len(audeo_tools)}")
    print(f"Mitto tools: {len(mitto_tools)}")
    if changed:
        print("Updated:")
        for rel in changed:
            print(f"  {rel}")
    else:
        print("No changes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
