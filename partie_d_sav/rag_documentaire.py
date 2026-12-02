from pathlib import Path
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
load_dotenv()

chemin = Path(__file__).parent / "manuels" / "manuel_px200.txt"

texte = chemin.read_text(encoding="utf-8")

documents = [
    Document(
        page_content=page,
        metadata={"source": "manuel_px200.txt"}
    )
    for page in texte.split("Page ")
    if page.strip()
]

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)
vector_store = InMemoryVectorStore.from_documents(
    documents,
    embeddings
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 2}
)

if __name__ == "__main__":
    resultats = retriever.invoke(
        "Que signifie un voyant orange clignotant ?"
    )

    for doc in resultats:
        print(doc.page_content)