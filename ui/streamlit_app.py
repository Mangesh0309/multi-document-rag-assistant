import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st

from app.rag.generator import generate_answer
from app.ingestion.pipeline import ingest_pdfs

st.set_page_config(page_title="Research Assistant", page_icon="📚")

st.title("📚 Multi-Document Research Assistant")

st.markdown(
"""
Upload research papers and ask questions about them.
The assistant will search across all documents and generate answers with sources.
"""
)

st.divider()

# ----------------------------
# Upload PDFs
# ----------------------------

st.subheader("Upload Research Papers")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:

    for file in uploaded_files:
        save_path = f"data/raw_pdfs/{file.name}"

        with open(save_path, "wb") as f:
            f.write(file.getbuffer())

    if st.button("Process Documents"):
        with st.spinner("Processing documents..."):
            ingest_pdfs()

        st.success("Documents indexed successfully!")

st.divider()

# ----------------------------
# Question section
# ----------------------------

st.subheader("Ask a Question")

question = st.text_input("Enter your question")

if question:

    with st.spinner("Searching documents..."):

        answer = generate_answer(question)

    st.markdown("### Answer")
    st.write(answer)