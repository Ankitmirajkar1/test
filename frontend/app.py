import streamlit as st

import requests

BACKEND_URL = "http://127.0.0.1:8000"

st.title(
    "Simple GenAI RAG App"
)

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    files = {
        "file": (
            uploaded_file.name,
            uploaded_file.getvalue(),
            "application/pdf"
        )
    }

    response = requests.post(
        f"{BACKEND_URL}/upload",
        files=files
    )

    st.success(
        response.json()["message"]
    )

question = st.text_input(
    "Ask Question"
)

if st.button("Submit"):

    response = requests.post(
        f"{BACKEND_URL}/ask",

        json={
            "question": question
        }
    )

    answer = response.json()["answer"]

    st.write("### Answer")

    st.write(answer)