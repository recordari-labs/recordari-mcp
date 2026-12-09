# Mitto by Recordari for Claude

![Mitto icon](.claude-plugin/icon.png)

[Mitto by Recordari](https://recordari.ai/en/mitto) finds people who match your ideal customer, writes to them and calls them with AI agents, while you set the rules. This plugin lets Claude build segments and prospect lists, run discovery, create and monitor email, voice and LinkedIn campaigns, and work through the replies in the inbox.

## What's included

- **Connector**: Mitto's remote MCP server at `https://api.recordari.ai/api/v1/mitto/mcp`, hosted by Recordari. Each person signs in with their own Mitto account through OAuth 2.0, and Claude only sees the tools that account's permissions allow.
- **Skill** `mitto-outbound-campaigns`: teaches Claude the order of work (segment, prospects, draft campaign, preview, activate) and makes it ask for explicit confirmation before anything that contacts a person, spends credits or deletes data.

## What the plugin sends and fetches

The plugin contains no code. Claude talks only to Mitto's MCP server at `api.recordari.ai`, over HTTPS. Some tools act outside Mitto on your behalf: they send emails from your verified sending domain, place calls with your voice agents, send LinkedIn messages, invitations and posts from your connected LinkedIn account, and look up contact data through data providers that spend your workspace credits. Campaigns are created as drafts and contact nobody until you activate them. Voice agents always identify themselves as AI. Data is processed under [Recordari's privacy policy](https://docs.recordari.ai/cumplimiento-y-legal/privacidad).

## Install

On claude.ai or in Cowork, add the marketplace from **Add > Add marketplace** on your plugins page with `recordari-labs/recordari-mcp`, then add **Mitto by Recordari** and connect its connector under **Connectors**.

In Claude Code:

```
/plugin install recordari-mitto --marketplace recordari-labs/recordari-mcp
```

## Requirements

A Mitto workspace on a Recordari plan that includes MCP (Team or above). Sending email needs a verified sending domain, and calls need a voice agent with a phone number.

## Links

- Documentation: https://docs.recordari.ai/en/mitto/guia-api/mcp
- Support: https://recordari.ai/en/contact or support@recordari.ai
- Terms: https://docs.recordari.ai/cumplimiento-y-legal/terminos-condiciones
