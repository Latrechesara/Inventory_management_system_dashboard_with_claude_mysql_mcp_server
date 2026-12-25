import asyncio
import sys
from mcp import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client


async def main():
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["inventory_mcp_server.py"],
    )
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = await session.list_tools()
            print("Tools:", [tool.name for tool in tools.tools])

            # Replace with an actual tool name and arguments from inventory_mcp_server.py:
            # result = await session.call_tool("your_tool_name", arguments={"arg": "value"})
            # print("Result:", result)


if __name__ == "__main__":
    asyncio.run(main())