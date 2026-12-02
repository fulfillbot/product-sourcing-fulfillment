// Ask the Fulfillbot MCP server which shipping channels reach a country.
// Uses a public tool, so no account or API key is needed.
// Run: npm install && npx tsx estimate-shipping.ts
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const transport = new StreamableHTTPClientTransport(new URL("https://api.fulfillbot.com/mcp"));
const client = new Client({ name: "fulfillbot-example", version: "1.0.0" });

await client.connect(transport);

const { tools } = await client.listTools();
console.log(`${tools.length} tools available`);

const result = await client.callTool({
  name: "estimate_shipping_options",
  arguments: { countryCode: "US", weightKg: 1 },
});
console.log(JSON.stringify(result.structuredContent, null, 2));

await client.close();
