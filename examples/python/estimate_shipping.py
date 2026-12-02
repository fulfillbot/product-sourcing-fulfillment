"""Ask the Fulfillbot MCP server which shipping channels reach a country.

Uses a public tool, so no account or API key is needed.
Run: pip install -r requirements.txt && python estimate_shipping.py  (Python 3.10+)
"""

import asyncio
import json

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

SERVER_URL = "https://api.fulfillbot.com/mcp"


async def main() -> None:
    async with streamable_http_client(SERVER_URL) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print(f"{len(tools.tools)} tools available")

            result = await session.call_tool(
                "estimate_shipping_options",
                {"countryCode": "US", "weightKg": 1},
            )
            print(json.dumps(result.structured_content, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(main())
