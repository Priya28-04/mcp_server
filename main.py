from mcp.server.fastmcp import FastMCP

mcp=FastMCP("Calculator")

@mcp.tool()
def add(a: float ,b:float)-> float:
    return a+b

@mcp.tool()
def sub(a:float ,b:float)->float:
    return a-b

@mcp.tool()
def multi(a:float,b:float)->float:
    return a*b

@mcp.tool()
def div(a:float,b:float) ->float:
    if b==0:
        raise ValueError("Division by zero is not allowed")
    return a/b

@mcp.tool()
def power(base:float ,exponent:float)->float:
    return base** exponent

@mcp.tool()
def square_root(number:float)->float:
    if number<0:
        raise ValueError("cannot Calculate the square root of negative values")
    return number ** 0.5

# def main():
#     print("Hello from calculator!")


if __name__ == "__main__":
    mcp.run()
  
