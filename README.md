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
| `get_interaction_utterances` | Transcription utterances of an interaction Requires `interactions:read`. |
| `search_meetings` | Searches video calls and in-person meetings by text in titles and/or transcripts (Full Text Search). |
| `search_meetings_semantic` | Same pipeline as the platform agent: embeddings in summary and transcript, compound subqueries, mandatory FGA. |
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
| `list_prospects` | `prospects:read` | List the workspace prospects (people), newest first. |
| `get_prospect` | `prospects:read` | Get one prospect: contact data, fit with each segment, lists, campaigns and custom fields. |
| `create_prospect` | `prospects:write` | Add one person to the workspace. |
| `import_prospects` | `prospects:write` | Import up to 5,000 people into an existing list (listId) or a new one (listName). |
| `set_prospect_control` | `prospects:write` | Take a prospect over ('human': campaigns stop acting on them) or hand them back ('agent'). |
| `list_prospect_lists` | `prospects:read` | List the prospect lists with how many people each has, and how many with email or phone. |
| `get_prospect_list` | `prospects:read` | Get one prospect list with its counts. |
| `add_prospects_to_list` | `prospects:write` | Add existing prospects to a list. |
| `get_prospect_history` | `prospects:read` | One prospect's story: the agent's plan for them, what it needs from a teammate, and everything that happened (emails and opens, replies, calls, decisions). |
| `list_pending_actions` | `prospects:read` | What Mitto is waiting on a teammate for: reviews and tasks on prospects in campaigns (approve a reply, make a call, decide what to do), oldest first, with the prospect, the campaign and what Mitto suggests. |
| `update_prospect` | `prospects:write` | Change a prospect's data (only the fields sent). |
| `delete_prospects` | `prospects:write` | Delete prospects from the workspace, their lists and their campaigns. |
| `find_contact_data` | `prospects:discover` | Look up the email and phone of prospects by their LinkedIn URL, in the background. |
| `reclassify_prospects` | `prospects:write` | Score prospects against every segment again, in the background (e.g. |
| `create_prospect_list` | `prospects:write` | Create an empty prospect list. |
| `update_prospect_list` | `prospects:write` | Rename a prospect list or change its segment. |
| `remove_prospects_from_list` | `prospects:write` | Take prospects out of a list; they stay in the workspace. |
| `delete_prospect_list` | `prospects:write` | Delete a list; its people stay in the workspace. |
| `list_segments` | `prospects:read` | List the segments (ideal customer profiles) prospects are scored against. |
| `get_segment` | `prospects:read` | Get one segment with all its criteria. |
| `draft_segment_from_website` | `prospects:write` | Read a company website and propose a segment (who to sell to). |
| `create_segment` | `prospects:write` | Create a segment (ideal customer profile). |
| `update_segment` | `prospects:write` | Edit a segment's name or criteria (only the fields sent). |
| `delete_segment` | `prospects:write` | Delete a segment; prospects stay and campaigns stop reading it. |
| `get_discovery_pricing` | `prospects:read` | Credits per person a discovery run charges: LinkedIn profile, plus email and phone when required. |
| `start_discovery` | `prospects:discover` | Search new people for a segment into a list. |
| `get_discovery_run` | `prospects:read` | A discovery run: its preview sample, the credits it would reserve and whether the wallet covers them, or its progress once approved. |
| `list_discovery_runs` | `prospects:read` | Recent discovery runs, newest first. |
| `approve_discovery_run` | `prospects:discover` | Approve a run in 'preview_ready': reserves its estimatedCredits and imports the people in the background. |
| `discard_discovery_run` | `prospects:write` | Drop a discovery preview. |
| `list_do_not_contact` | `prospects:read` | List the workspace exclusion list: emails, domains, LinkedIn profiles and LinkedIn companies (everyone working there, read from LinkedIn daily). |
| `add_to_do_not_contact` | `prospects:write` | Add emails, domains, LinkedIn profile URLs or LinkedIn company URLs (linkedin.com/company/…: excludes everyone working there) to the exclusion list. |
| `remove_from_do_not_contact` | `prospects:write` | Remove an entry from the exclusion list (its id from list_do_not_contact). |
| `list_linkedin_watched_profiles` | `prospects:read` | The LinkedIn profiles Mitto watches (teammates, competitors, influencers): whose reactions and comments it captures, whether it reveals their contact data, and how many people engaged. |
| `watch_linkedin_profile` | `prospects:write` | Start watching a LinkedIn profile or company page: everyone who reacts to or comments on its posts becomes a prospect. |
| `stop_watching_linkedin_profile` | `prospects:write` | Stop watching a LinkedIn profile. |
| `list_linkedin_engagements` | `prospects:read` | The latest people who reacted to or commented on the watched profiles' posts, newest first, with who they are. |
| `list_campaigns` | `campaigns:read` | List the campaigns with their status, channels and results. |
| `get_campaign` | `campaigns:read` | Get one campaign: sequence, segments, channels and results. |
| `get_campaign_activity` | `campaigns:read` | A campaign's latest activity: emails sent, replies, calls, meetings and bounces, newest first. |
| `list_workspace_activity` | `workspace-activity:read (or legacy campaigns:read)` | Workspace Activity feed: business events across Mitto (prospects, discovery, campaigns, emails, agent), newest first, paginated (page, limit). |
| `get_workspace_activity_entry` | `workspace-activity:read (or legacy campaigns:read)` | One activity entry with description and metadata (credits, discovery run id, errors, etc.). |
| `activate_campaign` | `campaigns:write` | Activate a campaign. |
| `relaunch_campaign_sequences` | `campaigns:write` | Start a campaign's current sequence over for some of its prospects, from now (e.g. |
| `generate_campaign_sequences` | `campaigns:write` | Enroll (if needed) and queue sequence generation for prospects in a draft, paused or active campaign. |
| `list_campaign_prospect_sequences` | `campaigns:read` | Each enrolled prospect's active plan and scheduled steps in a campaign. |
| `run_enrollment_next_step` | `campaigns:write` | Run one prospect's next pending step now instead of at its time. |
| `pause_campaign` | `campaigns:write` | Pause a campaign; its pending steps wait until it is activated again. |
| `create_campaign` | `campaigns:write` | Create a campaign as a draft (nobody is contacted until activate_campaign). |
| `update_campaign` | `campaigns:write` | Edit a campaign (only the fields sent). |
| `preview_campaign` | `campaigns:read` | What a saved campaign would do with a few people (up to 4): the plan and the personalised emails. |
| `get_campaign_pulse` | `campaigns:read` | Whether a campaign is really working: health (live, stalled, idle), alerts, what is next and when, and who is overdue or waiting for a person. |
| `duplicate_campaign` | `campaigns:write` | Copy a campaign as a new draft, with the same audience, sequence and settings. |
| `delete_campaign` | `campaigns:write` | Delete a campaign; it stops contacting anyone. |
| `list_inbox` | `campaigns:read` | The inbox: replies and finished calls from campaigns, newest first. |
| `reply_in_inbox` | `campaigns:write` | Answer a prospect's email in the same thread, from the campaign's sending domain. |
| `list_brand_voices` | `campaigns:read` | The brand voices campaign emails are written in (tone, style, phrases to use or avoid). |
| `get_brand_voice` | `campaigns:read` | Get one brand voice with all its settings. |
| `create_brand_voice` | `campaigns:write` | Create a brand voice. |
| `update_brand_voice` | `campaigns:write` | Edit a brand voice (only the fields sent). |
| `delete_brand_voice` | `campaigns:write` | Delete a brand voice. |
| `list_products` | `campaigns:read` | Products and offers the workspace sells (positioning context for campaign copy). |
| `get_product` | `campaigns:read` | One product with documentation and cached excerpt from its URL. |
| `draft_product_from_website` | `campaigns:write` | Read a product or company page and propose name, summary, value props and offer (nothing saved until create_product). |
| `create_product` | `campaigns:write` | Add a product to the catalog. |
| `update_product` | `campaigns:write` | Edit a product (only fields sent). |
| `delete_product` | `campaigns:write` | Delete a product. |
| `refresh_product_documentation` | `campaigns:write` | Re-scrape a product's documentationUrl into the cached excerpt. |
| `list_sending_domains` | `campaigns:read` | The domains campaign emails go out from, with their DNS records, verification and warm-up (emails allowed per day). |
| `get_sending_domain` | `campaigns:read` | Get one sending domain with its DNS records, verification and warm-up. |
| `add_sending_domain` | `campaigns:write` | Add a sending domain (a subdomain like mail.acme.com is best). |
| `verify_sending_domain` | `campaigns:write` | Check a sending domain's DNS records again. |
| `remove_sending_domain` | `campaigns:write` | Remove a sending domain. |
| `list_phone_numbers` | `voice-agents:read` | The numbers voice agents call from, and which agent uses each. |
| `list_voice_agents` | `voice-agents:read` | List the voice agents with their status, phone number and call results. |
| `get_voice_agent` | `voice-agents:read` | Get one voice agent with the markdown prompt it calls with, its first message and its tools. |
| `list_voice_agent_calls` | `voice-agents:read` | A voice agent's finished calls, newest first: who, result and summary. |
| `update_voice_agent` | `voice-agents:write` | Edit a voice agent (only the fields sent): its markdown prompt, first message, number, calling hours or status. |
| `start_voice_agent_test_call` | `voice-agents:write` | The voice agent calls this number now with its saved version, at any hour. |
| `list_linkedin_accounts` | `campaigns:read` | LinkedIn accounts connected to the workspace, and how many invitations, messages and posts each sent today. |
| `get_linkedin_connect_link` | `campaigns:write` | A short-lived link the user opens in the browser to connect their LinkedIn account. |
| `send_linkedin_connection` | `campaigns:write` | Send a LinkedIn invitation from a connected account. |
| `send_linkedin_message` | `campaigns:write` | Send a LinkedIn message from a connected account. |
| `list_linkedin_chats` | `campaigns:read` | Recent LinkedIn chats of a connected account. |
| `reply_linkedin_chat` | `campaigns:write` | Reply in a LinkedIn chat. |
| `publish_linkedin_post` | `campaigns:write` | Publish a post on the connected LinkedIn profile. |
| `create_voice_agent` | `voice-agents:write` | Create a voice agent (paused until it has a number). |
| `duplicate_voice_agent` | `voice-agents:write` | Copy a voice agent as a paused clone without a phone number. |
| `delete_voice_agent` | `voice-agents:write` | Delete a voice agent. |
| `take_over_voice_agent` | `voice-agents:write` | Take over an agent that is edited only in ElevenLabs, so Mitto can change it again. |
| `get_workspace_settings` | `campaigns:read` | Workspace defaults: sender, senderLocalPart, daily email cap, sign-off, footer, inboundNotify, and sendWindows (outbound hours per email / LinkedIn / voice). |
| `update_workspace_settings` | `campaigns:write` | Patch workspace sending settings. |

<!-- tools:mitto:end -->

---

## Keeping the tool lists current

[`scripts/sync_tools.py`](scripts/sync_tools.py) regenerates [`tools/audeo-tools.json`](tools/audeo-tools.json), [`tools/mitto-tools.json`](tools/mitto-tools.json), and the tool tables in these READMEs from the official docs. If `RECORDARI_API_KEY` is set, it also merges the live MCP `GET` tool lists. It exits 0 and writes nothing when there is no change.

A GitHub Action runs that script daily at 06:00 UTC and on `workflow_dispatch`. To also merge live tool lists in CI, add an optional `RECORDARI_API_KEY` repository secret.
