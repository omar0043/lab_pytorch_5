import asyncio
from typing import TypedDict

from dotenv import load_dotenv
from langgraph.graph import StateGraph, START, END
from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_mcp_adapters.client import MultiServerMCPClient

from garantie import consulter_garantie

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=120,
    max_retries=2
)


class EtatSAV(TypedDict):
    question: str
    image_ref: str
    categorie: str
    reponse: str


async def orchestrateur(state: EtatSAV):

    if state["reponse"]:
        return {}

    prompt = f"""
    Classe cette demande dans une seule catégorie :
    documentation ou garantie.

    Demande : {state['question']}

    Réponds uniquement par le nom de la catégorie.
    """

    categorie = (await llm.ainvoke(prompt)).text.strip().lower()

    if categorie not in ["documentation", "garantie"]:
        return {"reponse": "Demande non reconnue."}

    return {"categorie": categorie}


async def agent_garantie(state: EtatSAV):

    agent = create_agent(
        model=llm,
        tools=[consulter_garantie],
        system_prompt="Vérifie la garantie avec ton outil."
    )

    resultat = await agent.ainvoke({
        "messages": [("user", state["question"])]
    }, config={"recursion_limit": 8})

    return {"reponse": resultat["messages"][-1].text}


async def agent_documentaire(state: EtatSAV):

    client = MultiServerMCPClient({
        "sav": {
            "url": "http://127.0.0.1:8003/mcp",
            "transport": "streamable_http"
        }
    })

    tools = await client.get_tools()

    agent = create_agent(
        model=llm,
        tools=tools,
       system_prompt="""
         Tu es un agent documentaire SAV.

        - Utilise obligatoirement l'outil rag_multimodal.
        - Réponds uniquement à partir du résultat de cet outil.
        - N'ajoute aucune information non documentée.
        - Cite les numéros de pages du manuel.
        - Termine par une rubrique Sources.
        """
    )

    message = (
        f"{state['question']}\n"
        f"Référence image : {state['image_ref']}"
    )

    resultat = await agent.ainvoke({
        "messages": [("user", message)]
    }, config={"recursion_limit": 8})

    return {"reponse": resultat["messages"][-1].text}


def router(state: EtatSAV):

    if state["reponse"]:
        return END

    if state["categorie"] == "garantie":
        return "agent_garantie"

    return "agent_documentaire"


builder = StateGraph(EtatSAV)

builder.add_node("orchestrateur", orchestrateur)
builder.add_node("agent_garantie", agent_garantie)
builder.add_node("agent_documentaire", agent_documentaire)

builder.add_edge(START, "orchestrateur")
builder.add_conditional_edges("orchestrateur", router)

builder.add_edge("agent_garantie", "orchestrateur")
builder.add_edge("agent_documentaire", "orchestrateur")

graph = builder.compile()


async def main():

    resultat = await graph.ainvoke({
        "question": "Que signifie le voyant clignotant sur mon imprimante PX-200 ?",
        "image_ref": "img_px200_01",
        "categorie": "",
        "reponse": ""

    })

    print("Catégorie :", resultat["categorie"])
    print("Réponse :", resultat["reponse"])


if __name__ == "__main__":
    asyncio.run(main())