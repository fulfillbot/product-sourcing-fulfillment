<p align="center">
  <img src="assets/social-preview.png" alt="Fulfillbot sourcing and fulfillment MCP server and AI agent skill for Claude, ChatGPT, Claude Code and Cursor" width="760">
</p>

<h1 align="center">Fulfillbot China sourcing & dropshipping MCP server and AI skill</h1>

<p align="center">
  <a href="https://modelcontextprotocol.io"><img alt="MCP server" src="https://img.shields.io/badge/MCP-server-1B78D4"></a>
  <a href="#claude-code"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-D97757"></a>
  <a href="#claude-and-claude-desktop"><img alt="Works with Claude" src="https://img.shields.io/badge/works%20with-Claude-D97757"></a>
  <a href="#chatgpt"><img alt="Works with ChatGPT" src="https://img.shields.io/badge/works%20with-ChatGPT-10A37F"></a>
  <a href="#cursor-vs-code-and-other-assistants"><img alt="Works with Cursor" src="https://img.shields.io/badge/works%20with-Cursor-000000"></a>
  <a href="https://glama.ai/mcp/connectors/com.fulfillbot/sourcing-fulfillment"><img alt="Fulfillbot MCP connector on Glama" src="https://glama.ai/mcp/connectors/com.fulfillbot/sourcing-fulfillment/badges/score.svg"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue"></a>
  <a href="https://github.com/fulfillbot/product-sourcing-fulfillment/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/fulfillbot/product-sourcing-fulfillment?style=social"></a>
</p>

Connect your AI assistant to [Fulfillbot](https://fulfillbot.com) (fulfillbot.com), the China sourcing agent and fulfillment partner for online sellers, dropshippers, DTC brands and retail stores. Ask Claude, ChatGPT, Claude Code or Cursor in plain words to find suppliers, get quotes, check shipping options, and follow your purchase orders, stock and dropshipping orders.

⭐ **If this is useful to you, star the repo** to follow new tools and updates.

## Quick start

| Assistant | How to connect |
|---|---|
| **Claude Code** | `/plugin marketplace add fulfillbot/product-sourcing-fulfillment`, then `/plugin install fulfillbot@fulfillbot` |
| **Claude and Claude Desktop** | Add a custom connector: `https://api.fulfillbot.com/mcp` |
| **ChatGPT** | Add a custom connector: `https://api.fulfillbot.com/mcp` |
| **Cursor, VS Code and others** | See the [set-up guide](https://docs.fulfillbot.com/developers/mcp) |

No account needed to try it: ask about shipping options and how Fulfillbot works. To ask for quotes or follow your orders, sign in or create a free account when your assistant asks. New connections can view your data and submit sourcing requests; to place orders, request full access in **Settings → API access**.

## What you can ask

> "Find me a supplier in China for 500 bamboo phone stands and ask for a quote."

> "I run a gift shop and need 200 ceramic mugs with my logo. Can you get me a quote?"

> "What shipping options do you have to Germany for a 0.5 kg parcel?" *(no account needed)*

> "How much stock do I have of my best sellers, and which ones are running low?"

> "Preview a dropshipping order for 2 units of SKU MY-RED to Austin, Texas, and tell me the shipping options and fees."

> "Which of my purchase orders are still on the way, and when are they expected at the warehouse?"

> "Find me a supplier for 500 bamboo phone stands and send a sourcing request."

> "Request a shipment of 300 units from my inventory to my warehouse in Los Angeles, and keep me posted on its status."

## Our services

**Who we work with**

- Sellers looking for new products to sell
- Businesses looking for reliable suppliers and factories in China
- Dropshipping stores on Shopify and WooCommerce
- DTC brands building their own label
- Brick-and-mortar retail stores buying stock in bulk

**What we do**

- **Product sourcing:** we find suppliers in China and quote the products you want.
- **Purchasing:** we place purchase orders and follow them to our warehouse.
- **Quality inspection:** we check the goods when they arrive, with photos you can see.
- **Warehousing:** we keep your inventory and ship from stock.
- **Dropshipping and fulfillment:** we ship each store order straight to your customer, and send bulk shipments to your warehouse or shop.
- **Print on demand (POD):** your designs printed on products, made to order.
- **Custom branding and private label:** your logo on products and packaging, branded boxes and inserts.

Quality inspection photos, POD and custom branding are managed in the [Fulfillbot portal](https://fulfillbot.com).

## What it can do

- **Product sourcing and purchase orders**: follow sourcing requests, quotes and purchase orders, and submit new sourcing or reorder requests.
- **Dropshipping and order fulfillment**: preview and place dropshipping orders, change or cancel them, and track fulfillment.
- **Warehousing and inventory**: check products, stock in our warehouse and your wallet balance, and request bulk shipments.
- **Stores and branding**: map the SKUs of your Shopify or WooCommerce store to your products. Custom branding (logo, packaging and inserts) is managed in the [Fulfillbot portal](https://fulfillbot.com).

See every tool and its permission in the [set-up guide](https://docs.fulfillbot.com/developers/mcp).

## How it works

```mermaid
flowchart LR
    A["You ask in plain words"] --> B["Claude, ChatGPT,<br/>Claude Code or Cursor"]
    B -- "MCP over HTTPS" --> C["Fulfillbot MCP server<br/>api.fulfillbot.com/mcp"]
    C --> D["Your Fulfillbot account<br/>stock, orders, shipments"]
    S["Fulfillbot skill<br/>(rules and workflows)"] -.-> B
```

- **The MCP server** gives your assistant one tool for every Fulfillbot API endpoint.
- **The skill** teaches the assistant our rules: preview before ordering, idempotency keys, which actions charge your wallet, and how to handle errors.

## Safe by design

- **You choose the access.** When you sign in, you choose what the app can do; **Read only** is selected by default.
- **Orders need a preview first.** The assistant must preview an order and show you the shipping and fees before it can place it.
- **Retries never double-charge.** Write tools use idempotency keys, so a retry never creates an order twice.
- **Disconnect at any time.** Connected apps are listed under **Connected AI apps** in **Settings → API access**. Select **Disconnect** to remove an app's access at once.

## Install in detail

### Claude Code

Install the plugin, which adds the skill and the MCP server:

```
/plugin marketplace add fulfillbot/product-sourcing-fulfillment
/plugin install fulfillbot@fulfillbot
```

Then run `/mcp`, choose the **fulfillbot** server and sign in with your Fulfillbot account.

To get updates, run `/plugin marketplace update fulfillbot`, or turn on auto-update for the marketplace under `/plugin`.

Prefer an API key instead of signing in? See [Connect a developer tool](https://docs.fulfillbot.com/developers/mcp).

### Claude and Claude Desktop

1. Add a custom connector with the server address `https://api.fulfillbot.com/mcp`, then sign in with your Fulfillbot account and choose the access.
2. [Download the skill](https://docs.fulfillbot.com/skills/fulfillbot-sourcing-fulfillment.zip) and upload the zip as a custom skill in Claude's settings.

### ChatGPT

Add a custom connector with the server address `https://api.fulfillbot.com/mcp`, then sign in with your Fulfillbot account and choose the access.

### Cursor, VS Code and other assistants

For Cline, see [`llms-install.md`](llms-install.md). Copy [`skills/fulfillbot-sourcing-fulfillment`](skills/fulfillbot-sourcing-fulfillment) into your assistant's skills folder, or give it the contents of `SKILL.md`. To connect the MCP server from Cursor, VS Code or another MCP client, see the [set-up guide](https://docs.fulfillbot.com/developers/mcp).

## Feedback

Found a problem or have an idea for a new tool? [Open an issue](https://github.com/fulfillbot/product-sourcing-fulfillment/issues/new/choose). We read every one.

`SKILL.md` is published from the Fulfillbot developer docs, so we don't merge pull requests here. If you'd like a change, open an issue and we'll make it at the source. The latest version is always at <https://docs.fulfillbot.com/skills/fulfillbot-sourcing-fulfillment/SKILL.md>.

For account questions, contact us through [fulfillbot.com](https://fulfillbot.com).

## Links

- Fulfillbot: <https://fulfillbot.com>
- MCP set-up guide and tools: <https://docs.fulfillbot.com/developers/mcp>
- API documentation: <https://docs.fulfillbot.com>
- Fulfillbot on Glama (tool quality score, try it in the browser): <https://glama.ai/mcp/connectors/com.fulfillbot/sourcing-fulfillment>
- Fulfillbot in the official MCP Registry: <https://registry.modelcontextprotocol.io/v0.1/servers?search=com.fulfillbot/sourcing-fulfillment>

[MIT](LICENSE)
