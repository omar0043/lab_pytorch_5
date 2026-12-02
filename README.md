# TP5 - Agentic AI et MCP

**Réalisé par :** Omar ZOUITINA  
**École :** EMSI  
**Groupe :** IA G2

## Objectif

Développer des agents intelligents utilisant LangChain,
LangGraph, MCP, n8n et le RAG multimodal.

## Partie A - LangChain

- Création d'un agent avec Gemini.
- Gestion de la mémoire.
- Utilisation des outils et des middlewares.
- Création d'un chatbot Agentic RAG.

## Partie B - LangGraph

- Création de graphes et de workflows conditionnels.
- Développement d'un Agentic RAG.
- Tests avec LangGraph Studio.
- Création d'une interface Streamlit.

## Partie C - MCP

- Création d'un serveur MCP avec deux outils :
  addition et multiplication.
- Tests avec MCP Inspector.
- Création d'un client MCP Python.
- Agent LangChain connecté via Streamable HTTP.
- Agent n8n connecté au serveur MCP.
- Export du workflow n8n au format JSON.

### Résultats MCP Inspector

| Outil | Entrées | Résultat |
|---|---|---|
| Addition | 10 et 5 | 15 |
| Multiplication | 25 et 8 | 200 |

Les deux tests ont été réalisés avec succès.

## Partie D - Assistant SAV intelligent

Développement d'un système multi-agents composé de :

- Un orchestrateur LangGraph.
- Un agent documentaire RAG multimodal.
- Un agent de vérification des garanties.
- Un serveur MCP documentaire.
- Une interface Streamlit.

Les données du manuel, les images et le registre des
garanties sont fictifs et utilisés à des fins pédagogiques.

## Installation

```bash
uv sync
```

Créer un fichier `.env` contenant :

```env
GOOGLE_API_KEY=votre_cle_api
TAVILY_API_KEY=votre_cle_api
```

Les clés API ne doivent pas être publiées sur GitHub.

## Exécution

### LangGraph Studio

```bash
uv run langgraph dev
```

### Chatbot RAG Transformer

```bash
uv run streamlit run app.py
```

### Serveur MCP de calcul

```bash
uv run python mcp_server.py
```

### Agent MCP

```bash
uv run python mcp_agent.py
```

### MCP Inspector

```bash
npx @modelcontextprotocol/inspector
```

Endpoint : http://127.0.0.1:8002/mcp

Transport : Streamable HTTP.

### Serveur MCP SAV

```bash
uv run python partie_d_sav/serveur_mcp_sav.py
```

### Interface SAV

Dans un deuxième terminal :

```bash
uv run streamlit run partie_d_sav/app_sav.py --server.port 8502
```

## Résultats

- Vérification des garanties : réussie.
- Analyse multimodale des images : réussie.
- Orientation vers les agents spécialisés : réussie.
- Communication MCP : réussie.
- Tests MCP Inspector : réussis.
- Agent n8n : opérationnel.
- Réponses documentaires avec citation des pages : réussies.

## Technologies utilisées

Python, UV, Gemini, LangChain, LangGraph, Hugging Face,
MCP, Streamlit, Docker et n8n.