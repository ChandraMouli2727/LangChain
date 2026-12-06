from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

@mcp.tool()
def divide(a: int, b: int) -> int:
    """Divide two numbers"""
    return a / b

@mcp.tool()
def square(a: int) -> int:
    """Square a number"""
    return a * a

# The transport='stdio' argument tells server to 
# Use standard input and output for communication to receive and respond to tool function calls.
# This is useful for testing and debugging.
# You can also use the 'http' transport to 
# Use HTTP for communication.
# This is useful for production.
# You can also use the 'websocket' transport to 
# Use WebSocket for communication.
# This is useful for production.

if __name__ == "__main__":
    mcp.run(transport="stdio")
