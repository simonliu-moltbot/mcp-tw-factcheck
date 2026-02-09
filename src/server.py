import sys
import os
import json
import asyncio
import logging
from typing import Any, Sequence

# Add current directory to path so we can import local modules
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from mcp.server.models import InitializationOptions
import mcp.types as types
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server

# Configure logging to stderr to avoid corrupting stdout JSON-RPC
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    stream=sys.stderr
)
logger = logging.getLogger("mcp-tw-factcheck")

# Import logic safely
try:
    from logic import search_factcheck, get_latest_factchecks
except ImportError as e:
    logger.error(f"Failed to import logic: {e}")
    sys.exit(1)

server = Server("mcp-tw-factcheck")

@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="search_factcheck",
            description="Search Taiwan FactCheck Center for rumors and misinformation.",
            inputSchema={
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "Keywords to search (e.g., '地震', '疫苗', '詐騙')"
                    }
                },
                "required": ["query"]
            }
        ),
        types.Tool(
            name="get_latest_factchecks",
            description="Get the latest fact-check reports from Taiwan FactCheck Center.",
            inputSchema={
                "type": "object",
                "properties": {},
            }
        )
    ]

@server.call_tool()
async def handle_call_tool(
    name: str, arguments: dict | None
) -> list[types.TextContent | types.ImageContent | types.EmbeddedResource]:
    if name == "search_factcheck":
        query = arguments.get("query")
        if not query:
            return [types.TextContent(type="text", text="Error: query is required")]
        
        try:
            results = await search_factcheck(query)
            if not results:
                return [types.TextContent(type="text", text="No results found.")]
            
            # Format results as readable text
            text_output = f"Search Results for '{query}':\n\n"
            for item in results:
                text_output += f"- **{item['title']}**\n"
                if item.get("date"):
                    text_output += f"  Date: {item['date']}\n"
                if item.get("summary"):
                    text_output += f"  Summary: {item['summary']}\n"
                if item.get("url"):
                    text_output += f"  Link: {item['url']}\n"
                text_output += "\n"
                
            return [types.TextContent(type="text", text=text_output)]
        except Exception as e:
            logger.error(f"Error in search_factcheck: {e}")
            return [types.TextContent(type="text", text=f"Error: {str(e)}")]

    elif name == "get_latest_factchecks":
        try:
            results = await get_latest_factchecks()
            if not results:
                return [types.TextContent(type="text", text="No latest reports found.")]

            text_output = "Latest Fact-Check Reports:\n\n"
            for item in results:
                text_output += f"- **{item['title']}**\n"
                if item.get("date"):
                    text_output += f"  Date: {item['date']}\n"
                if item.get("summary"):
                    text_output += f"  Summary: {item['summary']}\n"
                if item.get("url"):
                    text_output += f"  Link: {item['url']}\n"
                text_output += "\n"

            return [types.TextContent(type="text", text=text_output)]
        except Exception as e:
            logger.error(f"Error in get_latest_factchecks: {e}")
            return [types.TextContent(type="text", text=f"Error: {str(e)}")]

    else:
        raise ValueError(f"Unknown tool: {name}")

async def main():
    try:
        async with stdio_server() as (read_stream, write_stream):
            await server.run(
                read_stream,
                write_stream,
                InitializationOptions(
                    server_name="mcp-tw-factcheck",
                    server_version="0.1.0",
                    capabilities=server.get_capabilities(
                        notification_options=NotificationOptions(),
                        experimental_capabilities={},
                    ),
                ),
            )
    except Exception as e:
        logger.critical(f"Server crashed: {e}")
        sys.stderr.write(f"Server crashed: {e}\n")
        sys.exit(1)

if __name__ == "__main__":
    asyncio.run(main())
