from __future__ import annotations
from fastmcp import FastMCP

# MCP server instance
mcp = FastMCP(name="ArithmeticCalculator")

def _as_number(x):
    if isinstance(x, (float, int)):
        return float(x)
    if isinstance(x, str):
        return float(x.strip())
    raise TypeError("Expected a number(int/float or numeric string)")


@mcp.tool
async def add(a: float, b: float) -> float:
    """Returns a + b"""
    return _as_number(a) + _as_number(b)

@mcp.tool
async def subtract(a: float, b: float) -> float:
    """Returns a - b"""
    return _as_number(a) - _as_number(b)

@mcp.tool
async def multiply(a: float, b: float) -> float:
    """Returns a * b"""
    return _as_number(a) * _as_number(b)

@mcp.tool
async def floor_divide(a: float, b: float) -> int:
    """Floor Division or Integer Division. Returns integer part when a is divided by b. Raises on division with zero."""
    if _as_number(b):
        return _as_number(a) // _as_number(b)
    raise ZeroDivisionError()

@mcp.tool
async def true_divide(a: float, b: float) -> float:
    """True division or Float division. Returns integer part when a is divided by b. Raises on division with zero."""
    if _as_number(b):
        return _as_number(a) / _as_number(b)
    raise ZeroDivisionError()
    
@mcp.tool
async def modulus(a: float, b: float) -> float:
    """Returns a % b. Raises on division with zero."""
    if _as_number(b):
        return _as_number(a) % _as_number(b)
    raise ZeroDivisionError()

@mcp.tool
async def power(a: float, b: float) -> float:
    """Returns a ** b"""
    return _as_number(a) ** _as_number(b)


if __name__ == "__main__":
    mcp.run()
