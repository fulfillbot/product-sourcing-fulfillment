# Examples

Short programs that connect to the Fulfillbot MCP server (`https://api.fulfillbot.com/mcp`) and call the public `estimate_shipping_options` tool. No account or API key is needed.

| Language | Run |
|---|---|
| TypeScript | `cd typescript && npm install && npm start` |
| Python 3.10+ | `cd python && pip install -r requirements.txt && python estimate_shipping.py` |

Both print the number of available tools and the shipping channels and delivery times to the United States for a 1 kg parcel.

To call account tools (quotes, orders, stock), create an API key in the Fulfillbot portal under **Settings → API access** and send it as `Authorization: Bearer <key>`. See the [set-up guide](https://docs.fulfillbot.com/developers/mcp).
