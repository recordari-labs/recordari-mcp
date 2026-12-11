# Audeo by Recordari for Claude

![Audeo icon](.claude-plugin/icon.png)

[Audeo by Recordari](https://recordari.ai/en/audeo) captures every call, meeting and message once, transcribes it, and turns it into one record. This plugin lets Claude search those conversations, read summaries, transcripts and action items, and answer questions with each fact linked to the conversation it came from.

## What's included

- **Connector**: Audeo's remote MCP server at `https://api.recordari.ai/api/v1/mcp`, hosted by Recordari. Each person signs in with their own Audeo account through OAuth 2.0, and Claude sees only the conversations that account can see.
- **Skill** `audeo-conversation-research`: teaches Claude to find the right meeting or call first, read the summary before the full transcript, and cite the meeting or call behind every answer.

All 18 Audeo tools only read data. The plugin doesn't create, change or delete anything in Audeo.

## What the plugin sends and fetches

The plugin contains no code. Claude talks only to Audeo's MCP server at `api.recordari.ai`, over HTTPS, to run the tools you ask for. Conversation data is processed under [Recordari's privacy policy](https://docs.recordari.ai/cumplimiento-y-legal/privacidad).

## Recording and consent

Audeo only works with conversations that your organization chose to record or upload, and this plugin never starts, joins or records a call. Under section 3.6 of [Recordari's terms of service](https://docs.recordari.ai/cumplimiento-y-legal/terminos-condiciones), organizations using Audeo must inform every participant that a conversation is recorded and obtain their consent, or rely on another valid legal basis, before recording. Participants can exercise their data protection rights, including deletion, as described in [Recordari's privacy policy](https://docs.recordari.ai/cumplimiento-y-legal/privacidad).

## Install

On claude.ai or in Cowork, add the marketplace from **Add > Add marketplace** on your plugins page with `recordari-labs/recordari-mcp`, then add **Audeo by Recordari** and connect its connector under **Connectors**.

In Claude Code:

```
/plugin install recordari-audeo --marketplace recordari-labs/recordari-mcp
```

## Requirements

An Audeo workspace on a Recordari plan that includes MCP (Team or above). Interaction tools (email, WhatsApp, voice notes) also need the `interactions:read` scope.

## Links

- Documentation: https://docs.recordari.ai/en/guia-api/mcp-server
- Quickstart: https://docs.recordari.ai/en/guia-api/mcp-quickstart
- Support: https://recordari.ai/en/contact or support@recordari.ai
- Terms: https://docs.recordari.ai/cumplimiento-y-legal/terminos-condiciones
