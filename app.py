import streamlit as st
from rag_graph import graph

st.title("Chatbot RAG - Transformer")

question = st.chat_input("Posez votre question sur le Transformer")

if question:
    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Recherche en cours..."):
            result = graph.invoke(
                {"messages": [("user", question)]},
                config={"recursion_limit": 6}
            )

            st.write(result["messages"][-1].text)