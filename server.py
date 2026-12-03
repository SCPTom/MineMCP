from mcp.server import MCPServer

from minecraft import Minecraft


class Server:
    def __init__(self, minecraft: Minecraft):
        self.minecraft = minecraft
        self.mcp = MCPServer("MineMCP")

        # Make the Minecraft methods available as MCP tools.
        self.mcp.tool()(self.minecraft.setBlock)
        self.mcp.tool()(self.minecraft.fill)
        self.mcp.tool()(self.minecraft.getPlayerPosition)
        self.mcp.tool()(self.minecraft.buildSphere)
        self.mcp.tool()(self.minecraft.whoIsOnline)

    def run(self):
        self.mcp.run(transport="stdio")
