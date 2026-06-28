# app.py

import streamlit as st

from RAG.assistant import (
    ask_spiritual_assistant
)

st.set_page_config(
    page_title="Spiritual Assistant",
    page_icon="🕉️"
)

st.title(
    "🕉️ Spiritual Assistant"
)

question = st.chat_input(
    "Ask a spiritual question..."
)

if question:

    st.chat_message(
        "user"
    ).write(question)

    response = ask_spiritual_assistant(
        question
    )

    if(isinstance(response,  str)):
            st.chat_message(
                "assistant"
            ).write(response)
    else:
            st.chat_message(
                "assistant"
            ).write(response["answer"])
        


    # with st.expander(
    #     "Sources"
    # ):

    #     for source in response[
    #         "sources"
    #     ]:
    #         st.write(source)