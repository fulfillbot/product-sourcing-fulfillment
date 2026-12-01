# Fulfillbot skills

Use your [Fulfillbot](https://fulfillbot.com) account from an AI assistant: check your wallet and stock, preview and place dropship orders, and follow purchase orders and shipments by asking in plain words.

This repository contains:

- **The Fulfillbot skill** ([`skills/fulfillbot/SKILL.md`](skills/fulfillbot/SKILL.md)). It teaches the assistant our rules: preview before ordering, idempotency keys, which actions charge your wallet, and how to handle errors.
- **A Claude Code plugin** that installs the skill and connects the Fulfillbot MCP server (`https://api.fulfillbot.com/mcp`) in one step.

You need a Fulfillbot account with API access. Request it in the portal under **Settings → API access**.

## Claude Code

Install the plugin, which adds the skill and the MCP server:

```
/plugin marketplace add fulfillbot/skills
/plugin install fulfillbot@fulfillbot
```

Then run `/mcp`, choose **fulfillbot** and sign in with your Fulfillbot account. Choose what the assistant can do; **Read only** is selected by default.

To get updates, run `/plugin marketplace update fulfillbot`, or turn on auto-update for the marketplace under `/plugin`.

Prefer an API key instead of signing in? See [Connect a developer tool](https://docs.fulfillbot.com/developers/mcp).

## Claude and Claude Desktop

1. Add a custom connector with the server address `https://api.fulfillbot.com/mcp`, then sign in with your Fulfillbot account and choose the access.
2. [Download the skill](https://docs.fulfillbot.com/skills/fulfillbot.zip) and upload the zip as a custom skill in Claude's settings.

## ChatGPT

Add a custom connector with the server address `https://api.fulfillbot.com/mcp`, then sign in with your Fulfillbot account and choose the access.

## Other assistants

Copy [`skills/fulfillbot`](skills/fulfillbot) into your assistant's skills folder, or give it the contents of `SKILL.md`. For Cursor, VS Code and other MCP clients, see the [set-up guide](https://docs.fulfillbot.com/developers/mcp).

## Disconnecting

Connected apps are listed under **Connected AI apps** in **Settings → API access**. Select **Disconnect** to remove an app's access at once.

## About this repository

`SKILL.md` is published from the Fulfillbot developer docs, where the latest version is always available at <https://docs.fulfillbot.com/skills/fulfillbot/SKILL.md>. Please report problems to Fulfillbot support rather than opening pull requests.

[MIT](LICENSE)
