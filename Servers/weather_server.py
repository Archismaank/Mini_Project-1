from langchain_tavily import TavilySearch
from mcp.server.fastmcp import FastMCP
from dotenv import load_dotenv
import os
load_dotenv()

tavily_key = os.getenv("TAVILY_API_KEY")

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location : str) -> str:
    """Get current weather of the location."""

    if not location or len(location) > 100:
        raise ValueError("Invalid location")
    
    try:
        tavily_tool = TavilySearch(max_results = 1)
        user_query = f"Current weather of the location: {location}"
        result = tavily_tool.invoke({"query" : user_query})
        return str(result)
    except Exception as e:
        return f"Weather lookup failed: {e}"

if __name__ == "__main__":
    mcp.run(transport = "stdio")