from mcp.server.fastmcp import FastMCP
from rag_multimodal import rag_multimodal

mcp = FastMCP(
    "Serveur MCP SAV",
    host="127.0.0.1",
    port=8003
)


@mcp.tool(name="rag_multimodal")
def rechercher_documentation(
    question: str,
    image_ref: str = ""
) -> str:
    """Recherche dans les manuels SAV et analyse une image éventuelle."""

    return rag_multimodal(question, image_ref)


if __name__ == "__main__":
    mcp.run(transport="streamable-http")