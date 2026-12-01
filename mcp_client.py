import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient

async def main():
    client = MultiServerMCPClient({
        "calcul": {
            "url": "http://127.0.0.1:8002/mcp",
            "transport": "streamable_http"
        }
    })

    tools = await client.get_tools()

    for tool in tools:
        print(tool.name, ":", tool.description)
    addition = next(t for t in tools if t.name == "addition")
    multiplication = next(t for t in tools if t.name == "multiplication")

    print(await addition.ainvoke({"a": 10, "b": 5}))
    print(await multiplication.ainvoke({"a": 10, "b": 5}))
if __name__ == "__main__":
    asyncio.run(main())