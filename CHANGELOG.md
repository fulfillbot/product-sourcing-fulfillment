# Changelog

## v1.1.0 (2026-12-17)

- **Help center search:** new public tool `search_help_center` finds step-by-step guides for the Fulfillbot portal, so your assistant can walk you through it with links to the articles. No account needed.
- **Answer quotes:** `accept_quote` accepts a quote's prices, `place_quote_order` creates a purchase order from a quote (accepting it first if needed; the purchase order waits for your payment in the portal), and `decline_quote` declines it with your feedback. They need the new permission `quotes:write`, which new assistant connections get with **Read, submit requests and accept quotes**. In ChatGPT, creating a purchase order from a quote stays in the portal.
- **Withdraw requests:** `cancel_request` withdraws a sourcing or reorder request we haven't started on.
- **More order details:** `get_order` shows what is due on an unpaid order, delivery tracking with the carrier's updates and expected delivery dates, how much shipping came to over the estimate, and the order's costs as on its invoice. `list_orders` can list only unpaid orders. `get_shipment` shows the shipment's costs.
- **Requests sync:** `list_requests` takes `updatedSince`, so you can fetch only the requests that changed.
- **More ChatGPT notifications:** in ChatGPT work mode, ask to be told when we reply to a request, when an order's tracking number arrives, when an order needs a top-up to ship and when a shipment's freight quote waits for your confirmation.
- **Skill:** covers the help center search, quote decisions and request withdrawal.

## Between releases (December 2026)

- Fulfillbot is listed in the [ChatGPT plugin directory](https://chatgpt.com/plugins/plugin_asdk_app_6b14c7badf9481919cb81ee9836ef108), the [Claude directory](https://claude.ai/directory/fulfillbot) and the GitHub MCP Registry.
- In ChatGPT work mode you can ask to be told when a quote is ready, an order ships, a shipment gets tracking numbers, a purchase order changes status or a top-up is approved.

## v1.0.0 (2026-12-01)

First public release.

- **MCP server** at `https://api.fulfillbot.com/mcp` with one tool for every Fulfillbot API endpoint: wallet, products and inventory, SKU mapping, dropshipping orders (preview, create, change, cancel), purchase orders, shipments, sourcing and reorder requests, and quotes.
- **Sign in with your Fulfillbot account** from Claude, Claude Desktop and ChatGPT (OAuth). You choose the access; Read only is the default.
- **Claude Code plugin**: `/plugin marketplace add fulfillbot/product-sourcing-fulfillment`, then `/plugin install fulfillbot@fulfillbot`.
- **Fulfillbot skill** (`fulfillbot-sourcing-fulfillment`): previews before ordering, idempotency keys, which actions charge your wallet, and error handling.
