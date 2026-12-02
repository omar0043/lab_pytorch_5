from rag_documentaire import retriever
from analyse_image import analyser_image
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=120,
    max_retries=2
)


def rag_multimodal(question: str, image_ref: str = "") -> str:

    description = analyser_image(image_ref) if image_ref else ""

    documents = retriever.invoke(
        question + "\n" + description
    )

    contexte = "\n\n".join(
        doc.page_content for doc in documents
    )

    prompt = f"""
    Tu es un assistant SAV.

    Question : {question}
    Description de l'image : {description}

    Extraits du manuel :
    {contexte}

    Réponds uniquement à partir du manuel.
    Cite les pages utilisées.
    Si les informations sont insuffisantes, indique-le.
    """

    return llm.invoke(prompt).text


if __name__ == "__main__":
    print(rag_multimodal(
        "Que signifie le pictogramme sur mon imprimante ?",
        "img_px200_01"
    ))