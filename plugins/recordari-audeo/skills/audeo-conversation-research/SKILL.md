---
name: audeo-conversation-research
description: Answer questions about the user's calls, meetings and messages recorded in Audeo by Recordari. Use when the user asks what was said or agreed in a meeting or call, wants a summary, transcript, action items or next steps, wants to find conversations with a person or about a topic, or wants counts and trends across their conversations.
---

# Research conversations in Audeo

Audeo's tools come from the `audeo` connector. Every Audeo tool only reads data; none of them changes anything in the user's workspace.

## Find the right conversation first

1. If the user names a person, use `find_meetings_by_participant` (video and in-person meetings) or `find_calls_by_participant` (phone calls).
2. If the user describes a topic in their own words, use `search_meetings_semantic`. Use `search_meetings` or `search_calls` when they give exact words that should appear in a title or transcript.
3. If the user gives a date range or wants a list, use `list_meetings` (excludes phone calls) or `list_calls` (phone calls only).
4. For facts about a person, such as their role, preferences or commitments, use `search_memory_statements`, and quote the evidence it returns.
5. When the user's account has interactions (email, WhatsApp, voice notes), use `list_interactions` and `get_interaction`.

When several conversations match, show the user a short list with date, title and participants, and ask which one they mean before reading transcripts.

## Read only what the question needs

- For "what happened" or "what did we agree", call `get_meeting_summary` first. Call `get_meeting_transcript` only when the user wants exact wording or the summary doesn't answer the question.
- For next steps, use `get_meeting_action_items`.
- `get_meeting_details` returns metadata, transcript and summary together. Use it when the user wants everything about one conversation.
- For an interaction, use `get_interaction_extractions` for structured fields and `get_interaction_utterances` for the transcript.
- For totals, durations and top participants, use `get_meetings_statistics`, and tell the user it works on a limited sample.

## Answer with sources

- Name the meeting or call (title and date) behind each fact.
- When the user wants to open a conversation in Audeo, call `build_platform_link` and give them the link.
- Quote transcripts briefly and attribute each quote to its speaker.
- If no conversation matches, say so and suggest a different name, topic or date range. Don't guess what was said.
