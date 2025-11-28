import asyncio
import logging
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp import types
from mcp.server.fastmcp import FastMCP

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
mcp = FastMCP("example-stdio-server")

@mcp.tool() 
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

@mcp.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@mcp.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@mcp.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }

if __name__ == "__main__":
    mcp.run()


#THIS FUCKING WORKS!!!!!!!!!!!!!!!!!!!!!!

#OMG I am gonna ring the dude at Microsoft responsible for updating this repo

#I spent way too much time trying to trouble shoot versioning issues and OMG I want to get him

#Anywho

#Run the server using the following command:

#python server.py

#To run the server using MCP inspector there is 1 prerequisite: 

#1. Install MCP inspector using the cmd line, npm install -g @modelcontextprotocol/inspector

#Once it is installed, run the following command in order to get it to appear in MCP inspector:

# npm install -g @modelcontextprotocol/inspector