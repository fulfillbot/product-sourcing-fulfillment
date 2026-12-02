# Installing the Fulfillbot MCP server

These instructions are for AI agents such as Cline that set up MCP servers for a user.

Fulfillbot (fulfillbot.com) is a hosted, remote MCP server. There is nothing to download, build or run locally: add the server URL to the MCP settings and you are done.

- **Server URL:** `https://api.fulfillbot.com/mcp`
- **Transport:** Streamable HTTP

## 1. Add the server (no account needed)

Add this entry to the MCP settings file (for Cline, `cline_mcp_settings.json`):

```json
{
  "mcpServers": {
    "fulfillbot": {
      "type": "streamableHttp",
      "url": "https://api.fulfillbot.com/mcp"
    }
  }
}
```

Without an account, two public tools work straight away:

- `get_fulfillbot_overview`: what Fulfillbot does and how pricing works.
- `estimate_shipping_options`: which shipping channels reach a country and how long delivery takes (for example `countryCode` "US", `weightKg` 1).

To check that the server works, call `estimate_shipping_options` with `countryCode` "US" and `weightKg` 1. It returns a list of shipping channels with delivery times.

## 2. Optional: connect the user's Fulfillbot account

Account tools (quotes, sourcing requests, purchase orders, stock, orders and shipments) need the user's Fulfillbot account. Ask the user whether they want to connect it. If they do:

1. The user creates a free account at https://fulfillbot.com if they don't have one.
2. In the Fulfillbot portal, under **Settings → API access**, they create an API key. If API access isn't turned on yet, they request it on the same page.
3. Ask the user for the key, then add it as a header:

```json
{
  "mcpServers": {
    "fulfillbot": {
      "type": "streamableHttp",
      "url": "https://api.fulfillbot.com/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_FULFILLBOT_API_KEY"
      }
    }
  }
}
```

Replace `YOUR_FULFILLBOT_API_KEY` with the user's key. Never print the key back in the chat or commit it to a repository.

## Notes

- Only the tools the key is allowed to use are listed. The user chooses the key's access in the portal; read-only keys can't change anything.
- Orders must be previewed with `preview_order` before `create_order`, and write tools take an idempotency key so retries never create an order twice.
- Full set-up guide and tool list: https://docs.fulfillbot.com/developers/mcp
