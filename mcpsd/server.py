from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name= "sbsa",stateless_http =True)

mcp_server = mcp.streamable_http_app()

@mcp.tool(name="addition")
def two_num(num:int,num2:int):
    "this function does addition of two number "
    return num + num2

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("server:mcp_server" ,host="0.0.0.0" , port=8000, reload = True)
    
