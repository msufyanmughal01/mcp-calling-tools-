import requests as req

payload ={
    "jsonrpc":"2.0",
    "method":"tools/call",
    "id":"1",
    "params":{
        "name":"addition",
        "arguments":{
            "num":23,
            "num2":34
        }
    }
}

header ={
    "Content-Type": "application/json",
    "Accept": "application/json,text/event-stream"
}

result = req.get("http://localhost:8000/mcp",json=payload,headers=header)

print(result.status_code)
print(result.text)
