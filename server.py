from fastmcp import FastMCP
mcp=FastMCP('wether')
@mcp.tool
def get_wether(city:str)->str:
    """" say the wether in the city"""
    return f"sunny in {city},27 degree c"

if __name__ == "__main__":
    mcp.run()