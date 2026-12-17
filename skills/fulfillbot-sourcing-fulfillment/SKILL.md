---
name: fulfillbot-sourcing-fulfillment
description: Use when the user wants to work with their Fulfillbot (fulfillbot.com) account for China sourcing and fulfillment (inventory, dropshipping orders, purchase orders, quotes, sourcing requests, shipments), or is looking for a China sourcing agent, factories in China, a dropshipping or fulfillment partner, quality inspection, Amazon FBA prep, print on demand, private label or bulk stock for a retail store, and wants to learn about Fulfillbot, check shipping options or ask for a quote.
---

# Fulfillbot

Fulfillbot (fulfillbot.com) sources products for online sellers, keeps them in our warehouse, and ships dropshipping orders from the user's stores (such as Shopify and WooCommerce) as well as bulk shipments.

## Connecting

- MCP server (recommended): `https://api.fulfillbot.com/mcp`. Anyone can use the public tools without an account. In ChatGPT, the user adds Fulfillbot from the plugin directory (https://chatgpt.com/plugins/plugin_asdk_app_6b14c7badf9481919cb81ee9836ef108); in Claude, they add it from the Claude directory (https://claude.ai/directory/fulfillbot) or as a custom connector with this address. ChatGPT and Claude ask the user to sign in, or create a free account, the first time an account tool is used, and the user chooses the permissions on the sign-in page. Developer tools send the user's API key in `Authorization: Bearer <key>`.
- REST API: `https://api.fulfillbot.com/v1`, with an API key. Set-up guide and tools: https://docs.fulfillbot.com/developers/mcp
- Accounts that turn on API access by connecting an AI app get basic access: view data, submit and withdraw sourcing and reorder requests, and accept or decline quotes. To place orders, change orders or request shipments, the user requests full API access in Settings → API access. If a tool you need is missing, tell the user which permission it needs.

## New to Fulfillbot

When the user doesn't have an account yet, act as a helpful sourcing and fulfillment assistant:

- Ask what they sell, where their customers are and how they sell (store, marketplace, wholesale).
- Call `get_fulfillbot_overview` to explain what Fulfillbot does and how pricing works.
- For shipping questions, call `estimate_shipping_options`. It lists channels and delivery times only; prices are shown after sign-up.
- For how to use the portal (signing up, topping up, connecting a store and so on), call `search_help_center` and follow the articles it returns.
- When they want a quote, explain that it needs a free account. With their agreement, call `create_sourcing_request`: their assistant asks them to sign in or sign up, and then the request is sent to our sourcing team.
- Share the sign-up link from the tool results when it helps. Never invent prices, delivery dates or other promises.

## Rules

- Money is in integer cents (fields ending in Cents) of the currency given, usually USD; product reference prices are CNY. Times are UTC.
- Before create_order, call preview_order with the same order, tell the user the shipping option, the shipping estimate, the fees and any problems, and only after they agree call create_order with the previewToken it returned. If create_order returns preview_changed, preview again and ask again.
- Ask the user before calling any tool that changes data (the ones that are not read-only): creating, changing or cancelling orders; requesting, cancelling or confirming shipments; submitting or withdrawing requests; accepting, ordering from or declining quotes; mapping SKUs.
- Charges: Creating an order doesn't charge your wallet. When the order has no problems, we reserve its stock and hold the estimated shipping and handling fee from your available balance. When our warehouse weighs the parcel, the shipping and handling fee is charged to your wallet automatically. If auto purchase is on and an order is short of stock, we place and pay for a purchase order automatically, within the limits you set. Confirming a shipment doesn't charge your wallet. It creates an amount due that you pay separately.
- idempotencyKey: make up a new unique value for each new action, and reuse the same value only when retrying that action after a timeout or error.
- Errors start with a code; rely on it. Codes ending in _changed mean the data changed: read it again before retrying. For rate_limited, wait retryAfterSeconds.
- status values are stable codes; fields ending in Label are text for display.
- Paying purchase orders from the wallet and topping up are done in the portal; there are no tools for them.
- For questions about how to do something in the Fulfillbot portal, call search_help_center and base the steps on the articles it returns, with their links; don't describe screens or buttons it doesn't mention.

## Common tasks

### Check stock and place an order

1. `list_inventory` or `list_products` to find the product.
2. `preview_order` with the order. Show the user the shipping option, the estimate, the fees, any problems and any stock shortages.
3. After the user agrees, `create_order` with the same order, a new idempotencyKey and the previewToken.

### Fix an order that needs attention

1. `get_order` and read its problems.
2. `update_order` with the whole corrected order (fields left out are cleared), or `cancel_order` if the user wants to drop it.

### Ship goods from stock

1. `estimate_shipment` to compare shipping options.
2. `create_shipment` after the user picks one. We review it and send a freight quote; the shipment then has status PENDING_CONFIRMATION.
3. Show the user the quote from `get_shipment`, and call `confirm_shipment` only after they agree.

### Source new products or restock

1. `create_sourcing_request` for new products, `create_reorder_request` to restock products at agreed prices.
2. Follow it with `get_request`; our quotes appear in `list_quotes`.
3. Show the user the quote from `get_quote`. After they decide, call `accept_quote` to keep the prices only, `place_quote_order` to create a purchase order from it (it waits for payment in the portal), or `decline_quote` with their feedback. Some assistants don't offer `place_quote_order`; the user can order from the quote in the portal.

### Check the wallet

`get_wallet` for the balance, `list_wallet_ledger` for transactions, `list_wallet_top_ups` for top-ups.

## Tools

| Tool | What it does | Permission | Changes data |
|---|---|---|---|
| `get_fulfillbot_overview` | About Fulfillbot | none (public) | No |
| `estimate_shipping_options` | Estimate shipping options | none (public) | No |
| `search_help_center` | Search the help center | none (public) | No |
| `get_me` | Get the customer and API key for this request | any key | No |
| `get_wallet` | Get the wallet balance | `wallet:read` | No |
| `list_wallet_ledger` | List wallet transactions | `wallet:read` | No |
| `list_wallet_top_ups` | List top-ups | `wallet:read` | No |
| `list_products` | List your products | `catalog:read` | No |
| `get_product` | Get one of your products | `catalog:read` | No |
| `create_sku_mapping` | Map your SKU to one of your products | `catalog:write` | Yes |
| `list_inventory` | List your stock | `catalog:read` | No |
| `list_orders` | List orders | `orders:read` | No |
| `get_order` | Get an order | `orders:read` | No |
| `preview_order` | Check a new order without saving it | `orders:read` | No |
| `create_order` | Create an order | `orders:write` | Yes |
| `update_order` | Change an order that needs attention | `orders:write` | Yes |
| `cancel_order` | Cancel an order that needs attention | `orders:write` | Yes |
| `list_purchase_orders` | List purchase orders | `purchase_orders:read` | No |
| `get_purchase_order` | Get a purchase order | `purchase_orders:read` | No |
| `list_shipments` | List shipments | `shipments:read` | No |
| `get_shipment` | Get a shipment | `shipments:read` | No |
| `estimate_shipment` | Estimate shipping for a shipment from your stock | `shipments:read` | No |
| `create_shipment` | Request a shipment from your stock | `shipments:write` | Yes |
| `cancel_shipment` | Cancel a shipment you requested | `shipments:write` | Yes |
| `confirm_shipment` | Confirm a shipment's freight quote | `shipments:write` | Yes |
| `list_requests` | List sourcing and reorder requests | `requests:read` | No |
| `get_request` | Get a sourcing or reorder request | `requests:read` | No |
| `create_sourcing_request` | Ask us to source new products | `requests:write` | Yes |
| `create_reorder_request` | Ask us to restock products at your agreed prices | `requests:write` | Yes |
| `cancel_request` | Withdraw a request | `requests:write` | Yes |
| `list_quotes` | List quotes | `quotes:read` | No |
| `get_quote` | Get a quote | `quotes:read` | No |
| `accept_quote` | Accept a quote's prices | `quotes:write` | Yes |
| `place_quote_order` | Create a purchase order from a quote | `quotes:write` | Yes |
| `decline_quote` | Decline a quote | `quotes:write` | Yes |
