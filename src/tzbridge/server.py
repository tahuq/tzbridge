"""MCP entry point: exposes the functions in core.py as tools over stdio."""
from mcp.server.fastmcp import FastMCP
from . import core

mcp = FastMCP("tzbridge")
mcp.tool()(core.convert)
mcp.tool()(core.overlap)

def main() -> None:
    mcp.run()

if __name__ == "__main__":
    main()
