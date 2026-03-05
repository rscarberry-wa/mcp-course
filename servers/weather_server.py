from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location: str) -> str:
    """Get weather for location."""
    return "It's raining!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")