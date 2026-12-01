from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

mcp = FastMCP(
    "Serveur de calcul",
    host="127.0.0.1",
    port=8002,
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=[
            "127.0.0.1:8002",
            "localhost:8002",
            "host.docker.internal",
            "host.docker.internal:8002"
        ]
    )
)

@mcp.tool()
def addition(a: float, b: float) -> float:
    """Additionne deux nombres."""
    return a + b

@mcp.tool()
def multiplication(a: float, b: float) -> float:
    """Multiplie deux nombres."""
    return a * b

if __name__ == "__main__":
    mcp.run(transport="streamable-http")