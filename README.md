# TP5 - Agentic AI et MCP

**Réalisé par :** Omar ZOUITINA  
**École :** EMSI  
**Groupe :** IA G2

## Objectif

Développer des agents intelligents utilisant LangChain,
LangGraph, MCP, n8n et le RAG multimodal.

## Partie A - LangChain

- Création d'un agent avec Gemini.
- Gestion de la mémoire et des outils.
- Utilisation des middlewares.
- Création d'un chatbot Agentic RAG.

## Partie B - LangGraph

- Création de graphes et de workflows conditionnels.
- Développement d'un Agentic RAG.
- Tests avec LangGraph Studio.
- Interface Streamlit.

## Partie C - MCP

- Serveur MCP proposant deux outils : addition et multiplication.
- Client MCP Python.
- Agent LangChain connecté via Streamable HTTP.
- Agent n8n connecté au serveur MCP.
- Export du workflow n8n au format JSON.

Le test MCP Inspector reste à réaliser en raison
d'un problème de connexion au registre npm.

## Partie D - Assistant SAV intelligent

Développement d'un système multi-agents composé de :

- Un orchestrateur LangGraph.
- Un agent documentaire RAG multimodal.
- Un agent de vérification des garanties.
- Un serveur MCP documentaire.
- Une interface Streamlit.

Les données du manuel et du registre des garanties
sont fictives et utilisées à des fins pédagogiques.

## Installation

```bash
uv sync
```

Créer un fichier `.env` contenant :

```env
GOOGLE_API_KEY=votre_cle_api
TAVILY_API_KEY=votre_cle_api
```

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

- Vérification de la garantie PX200-0042 : réussie.
- Analyse du pictogramme de l'imprimante : réussie.
- Orientation vers les agents spécialisés : réussie.
- Communication MCP : réussie.
- Réponses documentaires avec citation des pages : réussie.

## Technologies utilisées

Python, UV, Gemini, LangChain, LangGraph, Hugging Face,
MCP, Streamlit, Docker et n8n.