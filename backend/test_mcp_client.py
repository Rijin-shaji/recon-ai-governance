
import asyncio
from pprint import pprint
from fastmcp import Client
from fastmcp.client.transports import StdioTransport


async def main():

    # Start the Recon MCP server as a subprocess
    transport = StdioTransport(
        command=r"D:\New folder (2)\recon\Code\venv\Scripts\python.exe",
        args=[
            r"D:\New folder (2)\recon\Code\backend\mcp_server.py"
        ],
        cwd=r"D:\New folder (2)\recon\Code"
    )

    client = Client(transport)

    # Connect to the MCP server
    async with client:

        
        print("\nConnected to Recon MCP server!")

        # Discover available tools
        tools = await client.list_tools()

        print("\nAvailable MCP tools:")
        for tool in tools:
            print("-", tool.name)

        # Send an employee question to Recon
        question = "Can I deploy to production on Friday if CI has passed?"

        print("\nSending question to Recon:")
        print(question)

        result = await client.call_tool(
            "ask_recon_tool",
            {"question": question}
        )

        print("\nRecon response:")
        pprint(result.structured_content)



if __name__ == "__main__":
    asyncio.run(main())
