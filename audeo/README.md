# Audeo MCP server

<img src="../assets/audeo-icon-256.png" alt="Audeo icon" width="96" height="96">

**This repository contains documentation and registry metadata only; the servers are hosted by Recordari.**

[Audeo by Recordari](https://recordari.ai/en/audeo) is a remote MCP server that lets AI agents work with your calls, meetings and messages.

## What it does

Every call, meeting and message, transcribed.

Audeo transcribes calls, meetings, email, WhatsApp and voice notes, extracts structured data, and delivers it to your systems and agents over MCP.

Audeo by Recordari captures every call, meeting and message once, transcribes it, and turns it into one record your systems and AI agents can use. It collects from the tools you already run — Google Calendar, Google Meet, Microsoft Teams, Zoom, and phone systems such as Aircall, Ringover and 3CX — plus email, WhatsApp, and voice notes for in-room meetings.

Live calls and meetings become a transcript, key moments and next steps as people speak, with insights and blockers tagged while the conversation is still running. When a conversation ends, summaries, promises and next steps can land in your ERP, helpdesk and CRM — including HubSpot, Salesforce, Pipedrive and Zoho — attached to the right customer. Repeating complaints can show up as one thread rather than many disconnected touches.

Over MCP, a public API and webhooks, Audeo exposes transcripts, summaries and structured data extracted from conversations, including custom and dynamic fields, so agents can answer structured questions — counts, filters and trends across calls — with each fact linked to its source. Agents in Claude, ChatGPT, Gemini, Grok, Cursor, Copilot, Perplexity, Mistral, n8n and other MCP clients can search meetings and calls, follow action items, and work with that structured data.

Audeo is used by sales, support, account teams, supplier conversations, internal meetings, and research interviews. It is part of the Recordari ecosystem and shares one credit balance with Mitto and the other Recordari products: having another product costs nothing until you use it.

## Endpoint

| | |
| --- | --- |
| URL | `https://api.recordari.ai/api/v1/mcp` |
| Transport | Streamable HTTP (JSON-RPC 2.0) |
| Docs | [Audeo MCP server](https://docs.recordari.ai/en/guia-api/mcp-server) · [Quickstart](https://docs.recordari.ai/en/guia-api/mcp-quickstart) |
| Registry metadata | [`server.json`](server.json) (name: `io.github.recordari-labs/audeo`) |

`GET https://api.recordari.ai/api/v1/mcp` is a convenience REST endpoint that returns the tools available for your credential, with input schemas. `POST` to the same URL is the MCP protocol endpoint that clients use.

## Authentication

Two options, both documented officially:

1. **OAuth 2.0 Authorization Code + PKCE with Dynamic Client Registration (DCR).** Add only the server URL. The client registers its redirect URIs automatically and opens the Audeo consent screen. Requests then use `Authorization: Bearer <access_token>`.
2. **API key** in the `X-API-Key` header. Create keys in Audeo Settings > Developers > API Keys (administrators only).

The credential needs at least the `meetings:read` scope. With `interactions:read`, the four interaction tools also appear. Administrators can review and disconnect OAuth clients in Recordari Identity, Settings > Organization > MCP Connections.

Discovery metadata:

- `GET https://api.recordari.ai/.well-known/oauth-protected-resource/api/v1/mcp`
- `GET https://api.recordari.ai/.well-known/oauth-authorization-server`

## Install

### Claude (custom connector, OAuth)

Add a custom connector with URL `https://api.recordari.ai/api/v1/mcp`. Claude registers via DCR and opens the Audeo consent screen. Grant at least `meetings:read`.

### Claude Desktop or Cursor (API key)

```json
{
  "mcpServers": {
    "Audeo": {
      "url": "https://api.recordari.ai/api/v1/mcp",
      "headers": {
        "X-API-Key": "your_api_key_here"
      }
    }
  }
}
```

Claude Desktop config: macOS `~/Library/Application Support/Claude/claude_desktop_config.json`; Windows `%APPDATA%\Claude\claude_desktop_config.json`. In Cursor, add the same JSON in MCP settings and mention `@Audeo` in chat.

OAuth-capable clients only need the URL:

```json
{
  "mcpServers": {
    "Audeo": {
      "url": "https://api.recordari.ai/api/v1/mcp"
    }
  }
}
```

### Other MCP clients

Any client that supports remote MCP over Streamable HTTP can use the same URL. Prefer OAuth when the client can complete the browser flow; otherwise send `X-API-Key`. Audeo is used from Claude, ChatGPT, Gemini, Grok, Cursor, Copilot, Perplexity, Mistral, n8n and other MCP clients.

## Tools

14 tools, or 18 with the `interactions:read` scope. Meetings tools cover video and in-person meetings by default; dedicated call tools cover phone calls. Transcript, summary, details and action-item tools accept a meeting or call ID.

<!-- tools:audeo:start -->

**Interaction tools (require `interactions:read`)**

| Tool | Description |
| --- | --- |
| `get_interaction` | Gets an interaction by ID Requires `interactions:read`. |
| `list_interactions` | Lists interactions Requires `interactions:read`. |
| `get_interaction_extractions` | Structured extractions from an interaction Requires `interactions:read`. |
| `get_interaction_utterances` | Transcript utterances of an interaction Requires `interactions:read`. |

**Meetings**

| Tool | Description |
| --- | --- |
| `search_meetings` | Searches video calls and in-person meetings by text in titles and/or transcripts (Full Text Search). |
| `search_meetings_semantic` | Same pipeline as the platform agent: embeddings in summary and transcript, composite subqueries, mandatory FGA. |
| `search_memory_statements` | Semantic search on CRM statements (person_fact) with evidenceQuote. |
| `list_meetings` | Lists video calls and in-person meetings with structured filters (excludes phone calls). |
| `get_meeting_transcript` | Gets the detailed transcript with speaker attribution (meeting or call). |
| `get_meeting_summary` | Gets the AI-generated summary: text (summaryText), action items (actionItems / next_steps), and depending on the type, topics/highlights (meetings) or call insights (calls). |
| `get_meeting_details` | Gets full details of a meeting (metadata + transcript + summary). |
| `find_meetings_by_participant` | Finds meetings where a specific person participated. |
| `get_meeting_action_items` | Returns the structured next steps from the AI summary for a meeting or call ID. |
| `get_meetings_statistics` | Totals, average durations by activity type, and top participants (limited sample). |
| `build_platform_link` | Returns an absolute URL to open a resource in the web app (same tenant as the request). |

**Phone calls**

| Tool | Description |
| --- | --- |
| `list_calls` | Lists only phone calls (phonecall), with filters by date, title, participants, direction, and numbers. |
| `search_calls` | Search in titles and/or transcripts only for phone calls. |
| `find_calls_by_participant` | Same as find_meetings_by_participant but only for phone calls, with the same extra filters as list_calls (titleFilter, sortOrder, direction, numbers). |

<!-- tools:audeo:end -->

Machine-readable list: [`../tools/audeo-tools.json`](../tools/audeo-tools.json). Regenerated from the docs (and optionally the live server) by [`../scripts/sync_tools.py`](../scripts/sync_tools.py).

## Pricing

Shared Recordari credits. **MCP is included on the Team plan and above, not on the Free plan.** See [recordari.ai/pricing](https://recordari.ai/pricing).

## Screenshots

![Every call, meeting and message, transcribed](../assets/audeo-01-transcribed.png)

![Audeo listens while you work](../assets/audeo-02-listens.png)

![Every channel, one record](../assets/audeo-03-one-record.png)

![Sync what was said to your stack](../assets/audeo-04-sync-stack.png)

![Connect it to your favorite agent](../assets/audeo-05-agents.png)

## Links

- Product: [recordari.ai/en/audeo](https://recordari.ai/en/audeo)
- Docs: [docs.recordari.ai](https://docs.recordari.ai)
- LinkedIn: [Recordari](https://www.linkedin.com/company/recordari-ai)
- Contact: [hello@recordari.ai](mailto:hello@recordari.ai)
