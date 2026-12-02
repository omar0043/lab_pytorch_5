import asyncio
import streamlit as st
from orchestrateur import graph

st.set_page_config(
    page_title="Assistant SAV intelligent",
    page_icon="🤖"
)

st.title("🤖 Assistant SAV intelligent")
st.write("Assistance technique et vérification des garanties")

image_ref = st.selectbox(
    "Image de référence",
    ["", "img_px200_01"]
)

question = st.chat_input("Comment pouvons-nous vous aider ?")

if question:

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):

        with st.spinner("Traitement de votre demande..."):

            resultat = asyncio.run(graph.ainvoke({
                "question": question,
                "image_ref": image_ref,
                "categorie": "",
                "reponse": ""
            }))

            st.write(resultat["reponse"])
            st.caption(f"Catégorie : {resultat['categorie']}")