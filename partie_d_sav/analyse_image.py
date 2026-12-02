import base64
from pathlib import Path
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    timeout=120,
    max_retries=2
)


def analyser_image(reference: str) -> str:

    if reference != "img_px200_01":
        return "Image inconnue."

    chemin = Path(__file__).parent / "images" / "img_px200_01.png"

    image_base64 = base64.b64encode(
        chemin.read_bytes()
    ).decode("utf-8")

    message = HumanMessage(content=[
        {
            "type": "text",
            "text": "Décris le voyant et le pictogramme visibles sur cette image."
        },
        {
            "type": "image_url",
            "image_url": {
                "url": f"data:image/png;base64,{image_base64}"
            }
        }
    ])

    return llm.invoke([message]).text


if __name__ == "__main__":
    print(analyser_image("img_px200_01"))