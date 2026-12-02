# Changelog

## v1.0.0 (2026-12-01)

First public release.

- **MCP server** at `https://api.fulfillbot.com/mcp` with one tool for every Fulfillbot API endpoint: wallet, products and inventory, SKU mapping, dropshipping orders (preview, create, change, cancel), purchase orders, shipments, sourcing and reorder requests, and quotes.
- **Sign in with your Fulfillbot account** from Claude, Claude Desktop and ChatGPT (OAuth). You choose the access; Read only is the default.
- **Claude Code plugin**: `/plugin marketplace add fulfillbot/product-sourcing-fulfillment`, then `/plugin install fulfillbot@fulfillbot`.
- **Fulfillbot skill** (`fulfillbot-sourcing-fulfillment`): previews before ordering, idempotency keys, which actions charge your wallet, and error handling.
