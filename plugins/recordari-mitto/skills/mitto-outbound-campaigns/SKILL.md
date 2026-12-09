---
name: mitto-outbound-campaigns
description: Work with Mitto by Recordari to find prospects and run outreach. Use when the user wants to find people who match their ideal customer, build or clean prospect lists and segments, create, check or change email, voice or LinkedIn campaigns, read campaign replies in the inbox, manage voice agents or sending domains, or update the do-not-contact list.
---

# Prospecting and campaigns with Mitto

Mitto's tools come from the `mitto` connector. Many of them contact real people, spend the workspace's credits, or delete data, so follow the confirmation rules below on every request.

## Confirm before acting

Before you call a tool that does any of the following, tell the user exactly what will happen and wait for an explicit yes:

- **Contacts someone**: `activate_campaign`, `relaunch_campaign_sequences`, `run_enrollment_next_step`, `reply_in_inbox`, `send_linkedin_message`, `send_linkedin_connection`, `reply_linkedin_chat`, `publish_linkedin_post`, `start_voice_agent_test_call`
- **Spends credits**: `approve_discovery_run`, `find_contact_data`. Call `get_discovery_pricing` or `get_discovery_run` first and tell the user the credit cost
- **Deletes something**: `delete_prospects`, `delete_prospect_list`, `delete_segment`, `delete_campaign`, `delete_brand_voice`, `delete_voice_agent`, `remove_sending_domain`, `remove_from_do_not_contact`

Reading tools (`list_*`, `get_*`, `preview_campaign`, `get_campaign_pulse`) need no confirmation.

## Find prospects

1. Check the segments with `list_segments`. If the user has none, offer `draft_segment_from_website` with their company website, then `create_segment` once they accept it.
2. To find new people, call `start_discovery`, then `get_discovery_run` to show the preview sample and the credits it would reserve. Only call `approve_discovery_run` after the user agrees to the cost. Offer `discard_discovery_run` if they don't.
3. To bring in people they already have, use `import_prospects` (up to 5,000 per call) or `create_prospect`.
4. Check `list_do_not_contact` before outreach, and use `add_to_do_not_contact` when the user asks to exclude a person, domain or company.

## Build and launch a campaign

1. `create_campaign` makes a draft. Nobody is contacted until the campaign is activated.
2. Show the user `preview_campaign` (the plan and personalised emails for up to 4 people) before activation.
3. Make sure a sending domain is verified (`list_sending_domains`, `verify_sending_domain`) and, for calls, a voice agent has a phone number (`list_voice_agents`, `list_phone_numbers`).
4. Activate with `activate_campaign` only after the user confirms. Use `pause_campaign` if they want to stop.

## Follow up

- `get_campaign_pulse` tells whether a campaign is live, stalled or idle and what comes next. `get_campaign_activity` lists emails, replies, calls, meetings and bounces.
- `list_inbox` shows replies and finished calls. Draft the answer for the user to approve before `reply_in_inbox`.
- `list_pending_actions` lists what Mitto is waiting on a teammate for. `get_prospect_history` explains everything that happened with one person.
- `set_prospect_control` with `human` stops campaigns acting on a prospect so a teammate can take over.

Voice agents always identify themselves as AI. Never suggest hiding that.
