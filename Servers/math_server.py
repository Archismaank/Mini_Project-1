from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a:int, b:int) -> int:
    """Add two numbers and returns the result."""
    return a+b

@mcp.tool()
def sub(a:int, b:int) -> int:
    """Subtract two number and returns the result."""
    return a-b

@mcp.tool()
def multiply(a:int, b:int) -> int:
    """Multiply two numbers and returns the result."""
    return a*b

@mcp.tool()
def divide(a:int, b:int) -> int:
    """Divide two numbers and return the result."""
    if b == 0:
        raise ValueError("Cannot divide by 0.")
    return int(a/b)

@mcp.tool()
def mod(a:int, b:int) -> int:
    """Take modulous of two numbers and return the remainder as result."""
    return a%b

if __name__ == "__main__":
    mcp.run(transport = "stdio")