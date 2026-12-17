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
| Registry metadata | [`server.json`](server.json) (name: `ai.recordari/mitto`) |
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

**Tools**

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

Machine-readable list: [`../tools/mitto-tools.json`](../tools/mitto-tools.json). Regenerated from the docs (and optionally the live server) by [`../scripts/sync_tools.py`](../scripts/sync_tools.py).

## Pricing

Shared Recordari credits. Voice agents and dedicated numbers start on Team. **MCP is included on the Team plan and above, not on the Free plan.** Some Mitto limits (active prospects, ICPs, campaigns, domains, LinkedIn profiles) vary by plan. Discovery and enrichment spend credits. See [recordari.ai/pricing](https://recordari.ai/pricing).

## Links

- Product: [recordari.ai/en/mitto](https://recordari.ai/en/mitto)
- Docs: [docs.recordari.ai](https://docs.recordari.ai)
- LinkedIn: [Recordari](https://www.linkedin.com/company/recordari-ai)
- Contact: [hello@recordari.ai](mailto:hello@recordari.ai)
