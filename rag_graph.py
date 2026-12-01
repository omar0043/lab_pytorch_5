from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import (
    ChatGoogleGenerativeAI,
    GoogleGenerativeAIEmbeddings
)
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.tools import tool
from langgraph.graph import StateGraph, MessagesState, START
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=60,
    max_retries=2
)

# Préparation du RAG
pdf_path = Path(__file__).parent / "attention is all you need.pdf"

documents = PyPDFLoader(str(pdf_path)).load()

chunks = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
).split_documents(documents)

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

vector_store = InMemoryVectorStore.from_documents(
    chunks, embeddings
)

retriever = vector_store.as_retriever(search_kwargs={"k": 3})


@tool
def rechercher_document(question: str) -> str:
    """Recherche des informations dans le PDF Transformer."""
    return "\n\n".join(
        f"Page {doc.metadata['page'] + 1} : {doc.page_content}"
        for doc in retriever.invoke(question)
    )


tools = [rechercher_document]
llm_with_tools = llm.bind_tools(tools)


def agent(state: MessagesState):
    return {"messages": [llm_with_tools.invoke(state["messages"])]}


builder = StateGraph(MessagesState)

builder.add_node("agent", agent)
builder.add_node("tools", ToolNode(tools))

builder.add_edge(START, "agent")
builder.add_conditional_edges("agent", tools_condition)
builder.add_edge("tools", "agent")

graph = builder.compile()