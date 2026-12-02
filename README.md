# Recordari MCP servers

<img src="assets/audeo-icon-256.png" alt="Audeo icon" width="64" height="64"> <img src="assets/mitto-icon-256.png" alt="Mitto icon" width="64" height="64">

**This repository contains documentation and registry metadata only; the servers are hosted by Recordari.** There is no MCP server implementation here. The real code stays in Recordari's private repositories. What you connect to are two independent remote MCP servers in the Recordari ecosystem:

- **[Audeo](audeo/README.md)** — conversation capture and structured data for agents
- **[Mitto](mitto/README.md)** — outbound prospecting, email and voice campaigns

Both use **Streamable HTTP** (JSON-RPC 2.0). Each product has its own endpoint and is listed separately in the official MCP Registry.

> Registry metadata lives in [`audeo/server.json`](audeo/server.json) and [`mitto/server.json`](mitto/server.json). See [PUBLISHING.md](PUBLISHING.md) for how to publish them.

## Links

- Website: [recordari.ai](https://recordari.ai)
- Docs: [docs.recordari.ai](https://docs.recordari.ai)
- Audeo MCP docs: [docs.recordari.ai/en/guia-api/mcp-server](https://docs.recordari.ai/en/guia-api/mcp-server)
- Mitto MCP docs: [docs.recordari.ai/en/mitto/guia-api/mcp](https://docs.recordari.ai/en/mitto/guia-api/mcp)
- Pricing: [recordari.ai/pricing](https://recordari.ai/pricing)
- LinkedIn: [linkedin.com/company/recordari-ai](https://www.linkedin.com/company/recordari-ai)
- Contact: [hello@recordari.ai](mailto:hello@recordari.ai)

## Pricing

Recordari uses a shared, usage-based credit balance across products (Audeo, Mitto, and others). Having another product costs nothing until you use it. **MCP is included on the Team plan and above, not on the Free plan.** See [recordari.ai/pricing](https://recordari.ai/pricing) for current plans and credit prices.

---

## Audeo

Every call, meeting and message, transcribed.

Audeo transcribes calls, meetings, email, WhatsApp and voice notes, extracts structured data, and delivers it to your systems and agents over MCP.

Audeo by Recordari captures every call, meeting and message once and turns it into one record. It transcribes conversations as they happen, tags insights and blockers, and syncs summaries and next steps into the CRM, ERP and helpdesk you already use. Over MCP it also exposes structured data extracted from conversations, including custom and dynamic fields, so your agents can aggregate it and answer structured questions — counts, filters and trends across calls.

[Full product description and tools →](audeo/README.md)

### Endpoint and auth

| | |
| --- | --- |
| URL | `https://api.recordari.ai/api/v1/mcp` |
| Transport | Streamable HTTP (JSON-RPC 2.0) |
| Auth | OAuth 2.0 Authorization Code + PKCE with Dynamic Client Registration (DCR), or an API key in the `X-API-Key` header |
| Minimum scope | `meetings:read` (interaction tools also require `interactions:read`) |

OAuth clients (including Claude custom connectors) only need the URL. The client registers via DCR and opens the Audeo consent screen. API keys are created in Audeo Settings > Developers > API Keys (administrators only).

### Claude (custom connector, OAuth)

Add a custom connector and use this server URL:

```text
https://api.recordari.ai/api/v1/mcp
```

Claude registers via DCR, opens Recordari login, and shows the Audeo consent screen. Grant at least `meetings:read`.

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

### Other MCP clients

Any client that supports remote MCP over Streamable HTTP can connect with the same URL. Use OAuth when the client can complete the browser consent flow and send `Authorization: Bearer <access_token>`. Otherwise send `X-API-Key`. Audeo also works with clients such as ChatGPT, Gemini, Grok, Copilot, Perplexity, Mistral and n8n; follow each client's own remote-MCP setup and point it at the URL above. See the [Audeo MCP docs](https://docs.recordari.ai/en/guia-api/mcp-server) for discovery metadata and examples.

### Tools

14 tools, or 18 with the `interactions:read` scope.

<!-- tools:audeo:start -->

| Tool | Description |
| --- | --- |
| `get_interaction` | Gets an interaction by ID Requires `interactions:read`. |
| `list_interactions` | Lists interactions Requires `interactions:read`. |
| `get_interaction_extractions` | Structured extractions from an interaction Requires `interactions:read`. |
| `get_interaction_utterances` | Transcript utterances of an interaction Requires `interactions:read`. |
| `search_meetings` | Searches video calls and in-person meetings by text in titles and/or transcripts (Full Text Search). |
| `search_meetings_semantic` | Same pipeline as the platform agent: embeddings in summary and transcript, composite subqueries, mandatory FGA. |
| `search_memory_statements` | Semantic search on CRM statements (person_fact) with evidenceQuote. |
| `list_meetings` | Lists video calls and in-person meetings with structured filters (excludes phone calls). |
| `get_meeting_transcript` | Gets the detailed transcript with speaker attribution (meeting or call). |
| `get_meeting_summary` | Gets the AI-generated summary: text (summaryText), action items (actionItems / next_steps), and depending on the type, topics/highlights (meetings) or call insights (calls). |
| `get_meeting_details` | Gets full details of a meeting (metadata + transcript + summary). |
| `find_meetings_by_participant` | Finds meetings where a specific person participated. |
| `list_calls` | Lists only phone calls (phonecall), with filters by date, title, participants, direction, and numbers. |
| `search_calls` | Search in titles and/or transcripts only for phone calls. |
| `find_calls_by_participant` | Same as find_meetings_by_participant but only for phone calls, with the same extra filters as list_calls (titleFilter, sortOrder, direction, numbers). |
| `get_meeting_action_items` | Returns the structured next steps from the AI summary for a meeting or call ID. |
| `get_meetings_statistics` | Totals, average durations by activity type, and top participants (limited sample). |
| `build_platform_link` | Returns an absolute URL to open a resource in the web app (same tenant as the request). |

<!-- tools:audeo:end -->

### Screenshots

![Every call, meeting and message, transcribed](assets/audeo-01-transcribed.png)

![Audeo listens while you work](assets/audeo-02-listens.png)

![Every channel, one record](assets/audeo-03-one-record.png)

![Sync what was said to your stack](assets/audeo-04-sync-stack.png)

![Connect it to your favorite agent](assets/audeo-05-agents.png)

---

## Mitto

Find prospects and run AI outreach campaigns.

Mitto gathers leads from sources like ICP search, lists, Audeo and LinkedIn, runs email and voice campaigns, and works over MCP with your agent.

Mitto by Recordari is the outbound layer of the Recordari ecosystem: it brings in leads from different sources — ICP search, imported lists, Audeo and LinkedIn activity — then lets you segment them and run email and voice campaigns from your own domain and number, with follow-up from one inbox. Exclusions, hours and limits are checked before every contact. Voice agents always disclose they are AI. Mitto works over MCP with the agent you already use.

[Full product description and tools →](mitto/README.md)

### Endpoint and auth

| | |
| --- | --- |
| URL | `https://api.recordari.ai/api/v1/mitto/mcp` |
| Transport | Streamable HTTP (JSON-RPC 2.0). This is a **different server** from Audeo (`/api/v1/mcp`). |
| Auth | OAuth 2.0 Authorization Code + PKCE with DCR, or an API key in the `x-api-key` header (lowercase, as documented for Mitto) |
| Scopes | Each tool requires its own scope; the client only sees tools allowed by the credential |

Mitto Settings → MCP (`/settings/mcp`) shows the URL and a config snippet ready to copy. That page is only available if the organization's plan includes MCP (Team and above). Writing, deleting, or credit-spending tools require the assistant to confirm with the user first (per the docs).

### Claude (custom connector, OAuth)

Add a custom connector with this URL:

```text
https://api.recordari.ai/api/v1/mitto/mcp
```

Claude opens Recordari login and the consent screen.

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

### Other MCP clients

Use the Mitto URL above with Streamable HTTP. Prefer OAuth when the client supports it; otherwise send `x-api-key` (lowercase). The same family of MCP clients listed for Audeo can connect to Mitto as a separate server. See the [Mitto MCP docs](https://docs.recordari.ai/en/mitto/guia-api/mcp).

### Tools

<!-- tools:mitto:start -->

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
| `list_do_not_contact` | `prospects:read` | Do-not-contact list |
| `add_to_do_not_contact` | `prospects:write` | Adds emails, domains, or LinkedIn profiles |
| `remove_from_do_not_contact` | `prospects:write` | Removes an entry from the list |
| `list_linkedin_watched_profiles` | `prospects:read` | Watched profiles (teammates, competitors, influencers) and how many people interact |
| `watch_linkedin_profile` | `prospects:write` | Starts watching a profile or company page; with enrich it searches for email and phone for each person (spends credits) |
| `stop_watching_linkedin_profile` | `prospects:write` | Stops watching it (people remain as prospects) |
| `list_linkedin_engagements` | `prospects:read` | Latest reactions and comments, with who each person is |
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
| `list_voice_agents` | `voice-agents:read` | Agents, with their prompt, first message, and tools |
| `get_voice_agent` | `voice-agents:read` | Agents, with their prompt, first message, and tools |
| `list_voice_agent_calls` | `voice-agents:read` | Calls from an agent; transcript only if requested (includeTranscript) |
| `list_phone_numbers` | `voice-agents:read` | Numbers from which agents call |
| `update_voice_agent` | `voice-agents:write` | Edits prompt, first message, number, schedule, or status (syncs with ElevenLabs) |
| `start_voice_agent_test_call` | `voice-agents:write` | The agent calls a number now, as a test |

<!-- tools:mitto:end -->

---

## Keeping the tool lists current

[`scripts/sync_tools.py`](scripts/sync_tools.py) regenerates [`tools/audeo-tools.json`](tools/audeo-tools.json), [`tools/mitto-tools.json`](tools/mitto-tools.json), and the tool tables in these READMEs from the official docs. If `RECORDARI_API_KEY` is set, it also merges the live MCP `GET` tool lists. It exits 0 and writes nothing when there is no change.

A GitHub Action runs that script daily at 06:00 UTC and on `workflow_dispatch`. To also merge live tool lists in CI, add an optional `RECORDARI_API_KEY` repository secret.
