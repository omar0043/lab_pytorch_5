import asyncio
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient

load_dotenv()
async def main():
    client = MultiServerMCPClient({
        "calcul": {
            "url": "http://127.0.0.1:8001/mcp",
            "transport": "streamable_http"
        }
    })

    tools = await client.get_tools()

    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        timeout=120,
        max_retries=2
    )

    agent = create_agent(model=llm, tools=tools)

    result = await agent.ainvoke({
        "messages": [
            ("user", "Utilise tes outils pour calculer 25 multiplié par 8.")
        ]
    })

    print(result["messages"][-1].text)

if __name__ == "__main__":
    asyncio.run(main())