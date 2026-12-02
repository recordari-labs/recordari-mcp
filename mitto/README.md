# Mitto MCP server

<img src="../assets/mitto-icon-256.png" alt="Mitto icon" width="96" height="96">

**This repository contains documentation and registry metadata only; the servers are hosted by Recordari.**

[Mitto by Recordari](https://recordari.ai/en/mitto) is a remote MCP server for outbound prospecting and campaigns. It is a **different server** from Audeo.

## What it does

Find prospects and run AI outreach campaigns.

Mitto gathers leads from sources like ICP search, lists, Audeo and LinkedIn, runs email and voice campaigns, and works over MCP with your agent.

Mitto by Recordari finds people who fit your ideal customer, writes to them and calls them with AI agents — while you set the rules. You can bring in leads from different sources to start segmentation and campaigns: ICP search (Discovery), imported lists, contacts from Audeo, and LinkedIn activity on watched public profiles. Discovery and enrichment use market providers and spend credits.

Contact happens as email sequences and voice calls from your own domain and a dedicated number, in your brand voice. Autopilot, on plans that include it, can adjust channel and timing. Exclusions, hours and limits are checked before every contact. Voice agents always identify themselves as AI, in line with article 50 of the EU AI Act, and a teammate can take over a live call. Nothing launches until a list or segment, a domain, a brand voice, and (if calling) a voice agent with a number are ready.

Every email and call is logged, and replies land in one inbox, with a suggested reply and a handoff to a person when the agent should stop. When a call needs the full transcript, the thread can link to Audeo.

Mitto is agent-first: it works over MCP with Claude, ChatGPT, Gemini, Grok, Cursor, Copilot, Perplexity, Mistral, n8n and other MCP clients, so you can ask in your chat and Mitto does the work. It shares one credit balance with Audeo and the other Recordari products: having another product costs nothing until you use it.

## Endpoint

| | |
| --- | --- |
| URL | `https://api.recordari.ai/api/v1/mitto/mcp` |
| Transport | Streamable HTTP (JSON-RPC 2.0) |
| Docs | [Mitto MCP server](https://docs.recordari.ai/en/mitto/guia-api/mcp) |
| Registry metadata | [`server.json`](server.json) (name: `io.github.recordari-labs/mitto`) |
| In-app | Mitto Settings → MCP (`/settings/mcp`), on plans that include MCP |

`GET` on the same URL returns the tools your credential can use, with JSON Schema. `POST` is the MCP protocol endpoint.

## Authentication

1. **OAuth 2.0 Authorization Code + PKCE with DCR.** Used by connectors such as Claude. The client discovers the authorization server at `https://api.recordari.ai/.well-known/oauth-protected-resource/api/v1/mitto/mcp` and asks the user for permission.
2. **API key** in the `x-api-key` header (lowercase — this is the form in the official Mitto docs; Audeo uses `X-API-Key`). The simplest method for Cursor, scripts, or your own agents.

Each tool requires its own scope, and the client only sees the tools permitted by its credential. A key with `campaigns:read` will see campaign and inbox tools, but not prospect tools. Tools that spend credits, delete, or write to a prospect require the assistant to confirm with you before using them.

## Install

### Claude (custom connector, OAuth)

Add a custom connector with URL `https://api.recordari.ai/api/v1/mitto/mcp`. Claude takes you to Recordari to log in and accept permissions.

### Claude Desktop or Cursor (API key)

```json
{
  "mcpServers": {
    "mitto": {
      "url": "https://api.recordari.ai/api/v1/mitto/mcp",
      "headers": {
        "x-api-key": "YOUR_API_KEY"
      }
    }
  }
}
```

Claude Desktop config: macOS `~/Library/Application Support/Claude/claude_desktop_config.json`; Windows `%APPDATA%\Claude\claude_desktop_config.json`. In Cursor, add the same JSON in MCP settings.

### Other MCP clients

Any client that supports remote MCP over Streamable HTTP can use the Mitto URL. Prefer OAuth when the client supports the browser flow; otherwise send `x-api-key`. Mitto is used from Claude, ChatGPT, Gemini, Grok, Cursor, Copilot, Perplexity, Mistral, n8n and other MCP clients, as a separate server from Audeo.

## Tools

Long lists are truncated to 25 items by default (up to 100 with `limit`) to avoid filling the model's context. If a tool cannot be executed, the result is marked as an error with the reason in text.

<!-- tools:mitto:start -->

**Prospects and lists**

| Tool | Scope | Description |
| --- | --- | --- |
| `list_prospects` | `prospects:read` | Lists prospects; filter by list or search by name, company, or email |
| `get_prospect` | `prospects:read` | One prospect: data, fit with each segment, lists, campaigns, and custom fields |
| `get_prospect_history` | `prospects:read` | The agent's plan for that person, what it needs from a teammate, and everything that has happened |
| `list_pending_actions` | `prospects:read` | What the agent expects from your team across all campaigns (reviews and tasks), with suggestions |
| `list_prospect_lists` | `prospects:read` | Lists with their number of people |
| `get_prospect_list` | `prospects:read` | Lists with their number of people |
| `create_prospect` | `prospects:write` | Adds a person |
| `update_prospect` | `prospects:write` | Changes their data |
| `delete_prospects` | `prospects:write` | Deletes prospects from the workspace |
| `import_prospects` | `prospects:write` | Imports up to 5,000 people to an existing or new list |
| `set_prospect_control` | `prospects:write` | Takes control of a prospect (human) or returns it to the campaigns (agent) |
| `create_prospect_list` | `prospects:write` | Creates, renames, or deletes a list (people remain) |
| `update_prospect_list` | `prospects:write` | Creates, renames, or deletes a list (people remain) |
| `delete_prospect_list` | `prospects:write` | Creates, renames, or deletes a list (people remain) |
| `add_prospects_to_list` | `prospects:write` | Adds or removes prospects from a list |
| `remove_prospects_from_list` | `prospects:write` | Adds or removes prospects from a list |
| `find_contact_data` | `prospects:discover` | Finds email and phone for prospects via their LinkedIn (spends credits) |
| `reclassify_prospects` | `prospects:write` | Re-scores prospects against all segments (all or only missing ones, missing) |

**Segments and discovery**

| Tool | Scope | Description |
| --- | --- | --- |
| `list_segments` | `prospects:read` | Segments (ideal customer profiles) and their criteria |
| `get_segment` | `prospects:read` | Segments (ideal customer profiles) and their criteria |
| `draft_segment_from_website` | `prospects:write` | Reads a website and proposes a segment, without saving it |
| `create_segment` | `prospects:write` | Creates, edits, or deletes a segment |
| `update_segment` | `prospects:write` | Creates, edits, or deletes a segment |
| `delete_segment` | `prospects:write` | Creates, edits, or deletes a segment |
| `get_discovery_pricing` | `prospects:read` | Credits per person found |
| `start_discovery` | `prospects:discover` | Searches for people for a segment and prepares a preview (no charge) |
| `get_discovery_run` | `prospects:read` | Preview, cost, and progress of a search |
| `list_discovery_runs` | `prospects:read` | Preview, cost, and progress of a search |
| `approve_discovery_run` | `prospects:discover` | Approves the search: reserves credits and imports to the list |
| `discard_discovery_run` | `prospects:write` | Discards the preview |

**Do-not-contact list**

| Tool | Scope | Description |
| --- | --- | --- |
| `list_do_not_contact` | `prospects:read` | Do-not-contact list |
| `add_to_do_not_contact` | `prospects:write` | Adds emails, domains, or LinkedIn profiles |
| `remove_from_do_not_contact` | `prospects:write` | Removes an entry from the list |

**LinkedIn**

| Tool | Scope | Description |
| --- | --- | --- |
| `list_linkedin_watched_profiles` | `prospects:read` | Watched profiles (teammates, competitors, influencers) and how many people interact |
| `watch_linkedin_profile` | `prospects:write` | Starts watching a profile or company page; with enrich it searches for email and phone for each person (spends credits) |
| `stop_watching_linkedin_profile` | `prospects:write` | Stops watching it (people remain as prospects) |
| `list_linkedin_engagements` | `prospects:read` | Latest reactions and comments, with who each person is |

**Campaigns and inbox**

| Tool | Scope | Description |
| --- | --- | --- |
| `list_campaigns` | `campaigns:read` | Campaigns with status, channels, sequence, and results |
| `get_campaign` | `campaigns:read` | Campaigns with status, channels, sequence, and results |
| `get_campaign_activity` | `campaigns:read` | Latest emails, replies, calls, meetings, and bounces |
| `get_campaign_pulse` | `campaigns:read` | If the agent is actually working: what's next, what's delayed, who is waiting for a person |
| `preview_campaign` | `campaigns:read` | What it would do with up to 4 people (plan and personalized emails), without contacting anyone |
| `create_campaign` | `campaigns:write` | Creates (as draft) or edits a campaign: audience, Autopilot or sequence, channels, voice, domain, agent |
| `update_campaign` | `campaigns:write` | Creates (as draft) or edits a campaign: audience, Autopilot or sequence, channels, voice, domain, agent |
| `duplicate_campaign` | `campaigns:write` | Copies or deletes a campaign |
| `delete_campaign` | `campaigns:write` | Copies or deletes a campaign |
| `activate_campaign` | `campaigns:write` | Activates (same checks as the application) or pauses |
| `pause_campaign` | `campaigns:write` | Activates (same checks as the application) or pauses |
| `relaunch_campaign_sequences` | `campaigns:write` | Restarts the current sequence for some prospects, from now on (e.g., after fixing a voice agent). |
| `run_enrollment_next_step` | `campaigns:write` | Executes the next pending step for a prospect immediately (the enrollmentId comes from get_campaign_pulse); the campaign must be active |
| `list_inbox` | `campaigns:read` | Replies and finished calls, from newest to oldest |
| `reply_in_inbox` | `campaigns:write` | Replies to a prospect in the same email thread |
| `list_brand_voices` | `campaigns:read` | Brand voices |
| `get_brand_voice` | `campaigns:read` | Brand voices |
| `create_brand_voice` | `campaigns:write` | Creates, edits, or deletes a brand voice |
| `update_brand_voice` | `campaigns:write` | Creates, edits, or deletes a brand voice |
| `delete_brand_voice` | `campaigns:write` | Creates, edits, or deletes a brand voice |
| `list_sending_domains` | `campaigns:read` | Sending domains with their DNS, verification, and warming |
| `get_sending_domain` | `campaigns:read` | Sending domains with their DNS, verification, and warming |
| `add_sending_domain` | `campaigns:write` | Adds a domain (returns DNS), verifies it, or removes it |
| `verify_sending_domain` | `campaigns:write` | Adds a domain (returns DNS), verifies it, or removes it |
| `remove_sending_domain` | `campaigns:write` | Adds a domain (returns DNS), verifies it, or removes it |

**Voice agents**

| Tool | Scope | Description |
| --- | --- | --- |
| `list_voice_agents` | `voice-agents:read` | Agents, with their prompt, first message, and tools |
| `get_voice_agent` | `voice-agents:read` | Agents, with their prompt, first message, and tools |
| `list_voice_agent_calls` | `voice-agents:read` | Calls from an agent; transcript only if requested (includeTranscript) |
| `list_phone_numbers` | `voice-agents:read` | Numbers from which agents call |
| `update_voice_agent` | `voice-agents:write` | Edits prompt, first message, number, schedule, or status (syncs with ElevenLabs) |
| `start_voice_agent_test_call` | `voice-agents:write` | The agent calls a number now, as a test |

<!-- tools:mitto:end -->

Machine-readable list: [`../tools/mitto-tools.json`](../tools/mitto-tools.json). Regenerated from the docs (and optionally the live server) by [`../scripts/sync_tools.py`](../scripts/sync_tools.py).

## Pricing

Shared Recordari credits. Voice agents and dedicated numbers start on Team. **MCP is included on the Team plan and above, not on the Free plan.** Some Mitto limits (active prospects, ICPs, campaigns, domains, LinkedIn profiles) vary by plan. Discovery and enrichment spend credits. See [recordari.ai/pricing](https://recordari.ai/pricing).

## Links

- Product: [recordari.ai/en/mitto](https://recordari.ai/en/mitto)
- Docs: [docs.recordari.ai](https://docs.recordari.ai)
- LinkedIn: [Recordari](https://www.linkedin.com/company/recordari-ai)
- Contact: [hello@recordari.ai](mailto:hello@recordari.ai)
