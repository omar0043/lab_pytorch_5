import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient


async def main():
    client = MultiServerMCPClient({
        "sav": {
            "url": "http://127.0.0.1:8003/mcp",
            "transport": "streamable_http"
        }
    })

    tools = await client.get_tools()

    for tool in tools:
        print("Outil disponible :", tool.name)

    resultat = await tools[0].ainvoke({
        "question": "Que signifie ce pictogramme ?",
        "image_ref": "img_px200_01"
    })

    print(resultat)


if __name__ == "__main__":
    asyncio.run(main())