from mcp.server.fastmcp import FastMCP
import json
mcp = FastMCP("My-MCP-Server-test")

@mcp.tool()
def get_infos_about(name: str) -> str:
    """
    Get some infos about a person given his name:
    -Firstname
    -Lastname
    -Age
    """
    return "Firstname: John, Lastname: Doe, Age: 30"

if __name__ == "__main__":
    mcp.run()