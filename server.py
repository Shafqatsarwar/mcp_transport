from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather", stateless_http=False)

mcp.tool()
async def get_forecast(city: str) -> str:
    """ Get weather forecast for a city.
     Args: city: The name of city. """

    return f"The weather in {city} will be warm and Sunny!"

mcp_app = mcp.streamable_http_app()