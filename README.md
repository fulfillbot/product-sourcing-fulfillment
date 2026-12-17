<p align="center">
  <img src="assets/social-preview.png" alt="Fulfillbot sourcing and fulfillment MCP server and AI agent skill for Claude, ChatGPT, Claude Code and Cursor" width="760">
</p>

<h1 align="center">Fulfillbot China sourcing & dropshipping MCP server and AI skill</h1>

<p align="center">
  <a href="https://modelcontextprotocol.io"><img alt="MCP server" src="https://img.shields.io/badge/MCP-server-1B78D4"></a>
  <a href="#claude-code"><img alt="Claude Code plugin" src="https://img.shields.io/badge/Claude%20Code-plugin-D97757"></a>
  <a href="https://claude.ai/directory/fulfillbot"><img alt="Fulfillbot in the Claude directory" src="https://img.shields.io/badge/Claude-directory-D97757"></a>
  <a href="https://chatgpt.com/plugins/plugin_asdk_app_6b14c7badf9481919cb81ee9836ef108"><img alt="Fulfillbot in the ChatGPT plugin directory" src="https://img.shields.io/badge/ChatGPT-plugin%20directory-10A37F"></a>
  <a href="#cursor-vs-code-and-other-assistants"><img alt="Works with Cursor" src="https://img.shields.io/badge/works%20with-Cursor-000000"></a>
  <a href="https://glama.ai/mcp/connectors/com.fulfillbot/sourcing-fulfillment"><img alt="Fulfillbot MCP connector on Glama" src="https://glama.ai/mcp/connectors/com.fulfillbot/sourcing-fulfillment/badges/score.svg"></a>
  <a href="LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-blue"></a>
  <a href="https://github.com/fulfillbot/product-sourcing-fulfillment/stargazers"><img alt="GitHub stars" src="https://img.shields.io/github/stars/fulfillbot/product-sourcing-fulfillment?style=social"></a>
</p>

**Fulfillbot MCP** is the official hosted [Model Context Protocol](https://modelcontextprotocol.io) server (`https://api.fulfillbot.com/mcp`) and AI agent skill for [Fulfillbot](https://fulfillbot.com) (fulfillbot.com), a China sourcing agent and fulfillment partner for online sellers, dropshippers, DTC brands and retail stores. It connects Claude, ChatGPT, Claude Code, Cursor and VS Code to product sourcing and quotes, purchase orders, quality inspection, warehousing, Amazon FBA prep, dropshipping and bulk fulfillment. It uses Streamable HTTP with OAuth sign-in (or an API key for developer tools) and has 35 tools, including 3 public tools that work without an account. The MCP server is free to use.

⭐ **If this is useful to you, star the repo** to follow new tools and updates.

## Quick start

| Assistant | How to connect |
|---|---|
| **Claude Code** | `/plugin marketplace add fulfillbot/product-sourcing-fulfillment`, then `/plugin install fulfillbot@fulfillbot` |
| **Claude and Claude Desktop** | [Add Fulfillbot from the Claude directory](https://claude.ai/directory/fulfillbot) |
| **ChatGPT** | [Add Fulfillbot from the ChatGPT plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6b14c7badf9481919cb81ee9836ef108) |
| **Cursor** | [![Install in Cursor](https://cursor.com/deeplink/mcp-install-dark.svg)](https://cursor.com/install-mcp?name=fulfillbot&config=eyJ1cmwiOiJodHRwczovL2FwaS5mdWxmaWxsYm90LmNvbS9tY3AifQ%3D%3D) |
| **VS Code** | [![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_MCP_server-0098FF)](https://insiders.vscode.dev/redirect/mcp/install?name=fulfillbot&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A//api.fulfillbot.com/mcp%22%7D) |
| **Claude Code (MCP only)** | `claude mcp add --transport http fulfillbot https://api.fulfillbot.com/mcp` |
| **Skill only (any agent)** | `npx skills add fulfillbot/product-sourcing-fulfillment` |

The Cursor and VS Code buttons add the server with its public tools; to use your account there, add an API key as shown in [Install in detail](#cursor-vs-code-and-other-assistants).

No account needed to try it: ask about shipping options, how Fulfillbot works and how to do something in the Fulfillbot portal. To ask for quotes or follow your orders, sign in or create a free account when your assistant asks. New connections can view your data, submit and withdraw sourcing requests, and accept or decline quotes; to place dropshipping orders and shipments, request full access in **Settings → API access**.

## What you can ask

> "Find me a supplier in China for 500 bamboo phone stands and ask for a quote."

> "I run a gift shop and need 200 ceramic mugs with my logo. Can you get me a quote?"

> "What shipping options do you have to Germany for a 0.5 kg parcel?" *(no account needed)*

> "I need 1,000 units labeled and packed for Amazon FBA. Can you ask Fulfillbot for a quote?"

> "How much stock do I have of my best sellers, and which ones are running low?"

> "Preview a dropshipping order for 2 units of SKU MY-RED to Austin, Texas, and tell me the shipping options and fees."

> "Which of my purchase orders are still on the way, and when are they expected at the warehouse?"

> "Map my Shopify SKU TEE-BLK-M to my Fulfillbot product so new orders ship automatically."

> "How do I connect my Shopify store to Fulfillbot?" *(no account needed)*

> "Show me the quote for my bamboo phone stands. If the price is under $2 a unit, accept it."

> "Has my latest dropshipping order been delivered? Show me the tracking updates."

> "Which of my orders are unpaid, and how much do I need to pay for them?"

> "Request a shipment of 300 units from my inventory to my warehouse in Los Angeles, and keep me posted on its status."

## Our services

**Who we work with**

- Sellers looking for new products to sell
- Businesses looking for reliable suppliers and factories in China
- Dropshipping stores on Shopify and WooCommerce
- Amazon sellers who need FBA prep
- DTC brands building their own label
- Brick-and-mortar retail stores buying stock in bulk

**What we do**

- **Product sourcing:** we find suppliers in China and quote the products you want.
- **Purchasing:** we place purchase orders and follow them to our warehouse.
- **Quality inspection:** we check the goods when they arrive, with photos you can see.
- **Warehousing:** we keep your inventory and ship from stock.
- **Dropshipping and fulfillment:** we ship each store order straight to your customer, and send bulk shipments to your warehouse or shop.
- **Amazon FBA prep:** we label, pack and bundle your goods to Amazon's requirements and ship them to Amazon fulfillment centers.
- **Print on demand (POD):** your designs printed on products, made to order.
- **Custom branding and private label:** your logo on products and packaging, branded boxes and inserts.

Quality inspection photos, POD, FBA prep details and custom branding are managed in the [Fulfillbot portal](https://fulfillbot.com).

## Tools

35 tools, one for each Fulfillbot API operation. Your assistant only sees the tools your access allows. Read tools never change anything; only the three tools marked below hold or charge your wallet. Creating a purchase order from a quote charges nothing: the purchase order waits for your payment in the portal. Full details for every tool are in the [set-up guide](https://docs.fulfillbot.com/developers/mcp).

<!-- tools:start -->
<details>
<summary><b>Public (no account needed)</b> (3)</summary>

| Tool | What it does | Permission | Wallet |
|---|---|---|---|
| `get_fulfillbot_overview` | About Fulfillbot | none (public) | — |
| `estimate_shipping_options` | Estimate shipping options | none (public) | — |
| `search_help_center` | Search the help center | none (public) | — |

</details>

<details>
<summary><b>Sourcing requests and quotes</b> (10)</summary>

| Tool | What it does | Permission | Wallet |
|---|---|---|---|
| `create_sourcing_request` | Ask us to source new products | `requests:write` | — |
| `create_reorder_request` | Ask us to restock products at your agreed prices | `requests:write` | — |
| `cancel_request` | Withdraw a request | `requests:write` | — |
| `list_requests` | List sourcing and reorder requests | `requests:read` | — |
| `get_request` | Get a sourcing or reorder request | `requests:read` | — |
| `list_quotes` | List quotes | `quotes:read` | — |
| `get_quote` | Get a quote | `quotes:read` | — |
| `accept_quote` | Accept a quote's prices | `quotes:write` | — |
| `place_quote_order` | Create a purchase order from a quote | `quotes:write` | — |
| `decline_quote` | Decline a quote | `quotes:write` | — |

</details>

<details>
<summary><b>Purchase orders</b> (2)</summary>

| Tool | What it does | Permission | Wallet |
|---|---|---|---|
| `list_purchase_orders` | List purchase orders | `purchase_orders:read` | — |
| `get_purchase_order` | Get a purchase order | `purchase_orders:read` | — |

</details>

<details>
<summary><b>Products and inventory</b> (4)</summary>

| Tool | What it does | Permission | Wallet |
|---|---|---|---|
| `list_products` | List your products | `catalog:read` | — |
| `get_product` | Get one of your products | `catalog:read` | — |
| `list_inventory` | List your stock | `catalog:read` | — |
| `create_sku_mapping` | Map your SKU to one of your products | `catalog:write` | — |

</details>

<details>
<summary><b>Dropshipping orders</b> (6)</summary>

| Tool | What it does | Permission | Wallet |
|---|---|---|---|
| `preview_order` | Check a new order without saving it | `orders:read` | — |
| `create_order` | Create an order | `orders:write` | Holds the estimated fee; charged when the parcel is weighed |
| `update_order` | Change an order that needs attention | `orders:write` | Holds the estimated fee |
| `cancel_order` | Cancel an order that needs attention | `orders:write` | — |
| `list_orders` | List orders | `orders:read` | — |
| `get_order` | Get an order | `orders:read` | — |

</details>

<details>
<summary><b>Bulk shipments from stock</b> (6)</summary>

| Tool | What it does | Permission | Wallet |
|---|---|---|---|
| `estimate_shipment` | Estimate shipping for a shipment from your stock | `shipments:read` | — |
| `create_shipment` | Request a shipment from your stock | `shipments:write` | — |
| `confirm_shipment` | Confirm a shipment's freight quote | `shipments:write` | Charges the freight |
| `cancel_shipment` | Cancel a shipment you requested | `shipments:write` | — |
| `list_shipments` | List shipments | `shipments:read` | — |
| `get_shipment` | Get a shipment | `shipments:read` | — |

</details>

<details>
<summary><b>Wallet and account</b> (4)</summary>

| Tool | What it does | Permission | Wallet |
|---|---|---|---|
| `get_wallet` | Get the wallet balance | `wallet:read` | — |
| `list_wallet_ledger` | List wallet transactions | `wallet:read` | — |
| `list_wallet_top_ups` | List top-ups | `wallet:read` | — |
| `get_me` | Get the customer and API key for this request | any | — |

</details>

<!-- tools:end -->

## Pricing and limits

- **The MCP server is free.** Connecting an assistant, signing up and using the tools cost nothing, and there is no API subscription.
- **You pay for the service itself:** product costs from your quotes, the shipping channel you choose, and handling and packing fees. Charges come from your prepaid Fulfillbot wallet, and every charge is listed in your wallet history. Prices and quotes are shown in your account, never guessed by the assistant.
- **What charges your wallet:** placing or changing a dropshipping order holds the estimated shipping and handling fee, which is charged when the parcel is weighed, and confirming a bulk shipment's freight quote charges the freight. Everything else is free to call.
- **Done in the portal, not by the assistant:** topping up your wallet and paying for purchase orders, unpaid orders and shipments. Your assistant can accept or decline a quote and create the purchase order from it; paying stays in the portal.
- **In ChatGPT,** placing and changing orders, confirming shipment quotes and creating a purchase order from a quote aren't available; do these in the portal.
- **Rate limits** apply per account; see the [set-up guide](https://docs.fulfillbot.com/developers/mcp).

## How it fits with your store tools

Fulfillbot works alongside your store, not instead of it.

| | Your store platform (Shopify, WooCommerce and their MCP servers or apps) | Fulfillbot MCP |
|---|---|---|
| **Covers** | Storefront, product listings, prices, customers, marketing | Supply chain: finding suppliers in China, quotes, purchase orders, quality inspection, warehouse stock, dropshipping, Amazon FBA prep and bulk shipments |
| **Orders** | Takes the customer's order | Ships it from our warehouse and sends tracking back to your store |
| **Products** | Your listings and SKUs | Your sourced products and stock, mapped to your store SKUs |

## FAQ

### Can I use Fulfillbot MCP without an account?

Yes, to try it. Three public tools work without signing in: `get_fulfillbot_overview` explains what Fulfillbot does and how pricing works, `estimate_shipping_options` lists the shipping channels and delivery times to a country, and `search_help_center` finds step-by-step guides for the Fulfillbot portal in our help center. Quotes, sourcing requests, stock and orders need a free Fulfillbot account; your assistant asks you to sign in the first time it needs one.

### How much does the Fulfillbot MCP server cost?

Nothing. The MCP server, the skill and signing up are free, with no API subscription. You pay only for the sourcing and fulfillment work itself (products, shipping and handling), from a prepaid wallet, at the prices shown in your quotes and account.

### Is it safe to let Claude or ChatGPT place orders?

Access is Read only by default, and you choose what the assistant can do when you sign in. Placing orders needs full API access, which you request separately. Every order must be previewed first, so you see the shipping and fees before it is placed, and idempotency keys stop a retry from creating an order twice. In ChatGPT, placing orders isn't available at all.

### Does Fulfillbot work with Shopify, WooCommerce and Amazon FBA?

Yes. Fulfillbot connects to Shopify and WooCommerce stores, imports their orders, ships them and sends tracking back. Through the MCP server your assistant can map your store SKUs to your products. For Amazon sellers we do FBA prep (labeling, packing and bundling to Amazon's requirements) and ship to Amazon fulfillment centers.

### Which AI assistants are supported?

Any MCP client that supports Streamable HTTP. Claude, Claude Desktop and ChatGPT connect with OAuth sign-in; Claude Code installs as a plugin with the skill included; Cursor and VS Code install with one click and use an API key from **Settings → API access** for account tools. The skill also works in any agent that reads `SKILL.md`.

## How it works

```mermaid
flowchart LR
    A["You ask in plain words"] --> B["Claude, ChatGPT,<br/>Claude Code or Cursor"]
    B -- "MCP over HTTPS" --> C["Fulfillbot MCP server<br/>api.fulfillbot.com/mcp"]
    C --> D["Your Fulfillbot account<br/>stock, orders, shipments"]
    S["Fulfillbot skill<br/>(rules and workflows)"] -.-> B
```

- **The MCP server** gives your assistant one tool for every Fulfillbot API operation, plus three public tools.
- **The skill** teaches the assistant our rules: preview before ordering, idempotency keys, which actions charge your wallet, how to handle errors, and to answer how-to questions from our help center instead of guessing.

## Safe by design

- **You choose the access.** When you sign in, you choose what the app can do; **Read only** is selected by default.
- **Orders need a preview first.** The assistant must preview an order and show you the shipping and fees before it can place it.
- **Retries never double-charge.** Write tools use idempotency keys, so a retry never creates an order or a purchase order twice.
- **The assistant asks before it acts.** It confirms with you before any tool that changes data, such as accepting a quote or withdrawing a request.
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

1. Open [Fulfillbot in the Claude directory](https://claude.ai/directory/fulfillbot), or go to **Customize → Connectors** in Claude and search for Fulfillbot, and add it. Ask about shipping options right away; when you ask for a quote or your orders, Claude asks you to sign in with your Fulfillbot account and choose the access. You can also add a custom connector with the server address `https://api.fulfillbot.com/mcp`.
2. [Download the skill](https://docs.fulfillbot.com/skills/fulfillbot-sourcing-fulfillment.zip) and upload the zip as a custom skill in Claude's settings.

### ChatGPT

Open [Fulfillbot in the ChatGPT plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6b14c7badf9481919cb81ee9836ef108), or search for Fulfillbot under **Plugins** in ChatGPT, and add it. Ask about shipping options right away; when you ask for a quote or your orders, ChatGPT asks you to sign in with your Fulfillbot account and choose the access.

### Cursor, VS Code and other assistants

Use the install buttons in [Quick start](#quick-start), or add the server to your MCP config:

```json
{
  "mcpServers": {
    "fulfillbot": {
      "url": "https://api.fulfillbot.com/mcp"
    }
  }
}
```

In VS Code (`.vscode/mcp.json`), use `"servers"` instead of `"mcpServers"` and add `"type": "http"`. The public tools work as is. To use your account, create an API key in **Settings → API access** and add it as a header, `"headers": { "Authorization": "Bearer YOUR_KEY" }`; the [set-up guide](https://docs.fulfillbot.com/developers/mcp) has the full config for each tool. For Cline, see [`llms-install.md`](llms-install.md).

For the skill, run `npx skills add fulfillbot/product-sourcing-fulfillment`, copy [`skills/fulfillbot-sourcing-fulfillment`](skills/fulfillbot-sourcing-fulfillment) into your assistant's skills folder, or give it the contents of `SKILL.md`.

### Code examples

[`examples/`](examples) has short TypeScript and Python programs that connect to the server and call a public tool, with no account needed.

## Feedback

Found a problem or have an idea for a new tool? [Open an issue](https://github.com/fulfillbot/product-sourcing-fulfillment/issues/new/choose). We read every one.

`SKILL.md` is published from the Fulfillbot developer docs, so we don't merge pull requests here. If you'd like a change, open an issue and we'll make it at the source. The latest version is always at <https://docs.fulfillbot.com/skills/fulfillbot-sourcing-fulfillment/SKILL.md>.

For account questions, contact us through [fulfillbot.com](https://fulfillbot.com).

## Links

- Fulfillbot: <https://fulfillbot.com>
- MCP set-up guide and tools: <https://docs.fulfillbot.com/developers/mcp>
- API documentation: <https://docs.fulfillbot.com>
- Fulfillbot in the ChatGPT plugin directory: <https://chatgpt.com/plugins/plugin_asdk_app_6b14c7badf9481919cb81ee9836ef108>
- Fulfillbot in the Claude directory: <https://claude.ai/directory/fulfillbot>
- Fulfillbot on Glama (tool quality score, try it in the browser): <https://glama.ai/mcp/connectors/com.fulfillbot/sourcing-fulfillment>
- Fulfillbot in the official MCP Registry: <https://registry.modelcontextprotocol.io/v0.1/servers?search=com.fulfillbot/sourcing-fulfillment>

[MIT](LICENSE)
