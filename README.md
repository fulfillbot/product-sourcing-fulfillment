# Fulfillbot sourcing & fulfillment MCP server and AI skill

Connect your AI assistant to [Fulfillbot](https://fulfillbot.com) (fulfillbot.com), the product sourcing and order fulfillment service for online sellers. Ask Claude, ChatGPT, Claude Code or Cursor in plain words to check your stock, place dropshipping orders and follow your purchase orders and shipments.

**What you can do from your AI assistant**

- **Product sourcing and purchase orders**: follow sourcing requests, quotes and purchase orders, and submit new sourcing or reorder requests.
- **Dropshipping and order fulfillment**: preview and place dropshipping orders, change or cancel them, and track fulfillment.
- **Warehousing and inventory**: check products, stock in our warehouse and your wallet balance, and request bulk shipments.
- **Stores and branding**: map the SKUs of your Shopify or WooCommerce store to your products. Custom branding (logo, packaging and inserts) is managed in the [Fulfillbot portal](https://fulfillbot.com).

This repository contains:

- **The Fulfillbot skill** ([`skills/fulfillbot-sourcing-fulfillment/SKILL.md`](skills/fulfillbot-sourcing-fulfillment/SKILL.md)). It teaches the assistant our rules: preview before ordering, idempotency keys, which actions charge your wallet, and how to handle errors.
- **A Claude Code plugin** that installs the skill and connects the Fulfillbot MCP server (`https://api.fulfillbot.com/mcp`) in one step.

You need a Fulfillbot account with API access. [Sign up at fulfillbot.com](https://fulfillbot.com), then request API access in the portal under **Settings → API access**.

## Claude Code

Install the plugin, which adds the skill and the MCP server:

```
/plugin marketplace add fulfillbot/sourcing-fulfillment-mcp
/plugin install fulfillbot@fulfillbot
```

Then run `/mcp`, choose the **fulfillbot** server and sign in with your Fulfillbot account. Choose what the assistant can do; **Read only** is selected by default.

To get updates, run `/plugin marketplace update fulfillbot`, or turn on auto-update for the marketplace under `/plugin`.

Prefer an API key instead of signing in? See [Connect a developer tool](https://docs.fulfillbot.com/developers/mcp).

## Claude and Claude Desktop

1. Add a custom connector with the server address `https://api.fulfillbot.com/mcp`, then sign in with your Fulfillbot account and choose the access.
2. [Download the skill](https://docs.fulfillbot.com/skills/fulfillbot-sourcing-fulfillment.zip) and upload the zip as a custom skill in Claude's settings.

## ChatGPT

Add a custom connector with the server address `https://api.fulfillbot.com/mcp`, then sign in with your Fulfillbot account and choose the access.

## Cursor, VS Code and other assistants

Copy [`skills/fulfillbot-sourcing-fulfillment`](skills/fulfillbot-sourcing-fulfillment) into your assistant's skills folder, or give it the contents of `SKILL.md`. To connect the MCP server from Cursor, VS Code or another MCP client, see the [set-up guide](https://docs.fulfillbot.com/developers/mcp).

## Disconnecting

Connected apps are listed under **Connected AI apps** in **Settings → API access**. Select **Disconnect** to remove an app's access at once.

## Links

- Fulfillbot: <https://fulfillbot.com>
- MCP set-up guide and tools: <https://docs.fulfillbot.com/developers/mcp>
- API documentation: <https://docs.fulfillbot.com>

`SKILL.md` is published from the Fulfillbot developer docs, where the latest version is always available at <https://docs.fulfillbot.com/skills/fulfillbot-sourcing-fulfillment/SKILL.md>. Please report problems to Fulfillbot support rather than opening pull requests.

[MIT](LICENSE)
