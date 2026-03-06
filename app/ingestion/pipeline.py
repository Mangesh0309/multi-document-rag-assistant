import os

from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunking import chunk_documents
from app.retrieval.vector_store import create_vector_store


def ingest_pdfs(pdf_folder="data/raw_pdfs"):

    all_docs = []

    for file in os.listdir(pdf_folder):

        if file.endswith(".pdf"):

            path = os.path.join(pdf_folder, file)

            docs = load_pdf(path)

            all_docs.extend(docs)

    print(f"Loaded {len(all_docs)} pages")

    chunks = chunk_documents(all_docs)

    print(f"Created {len(chunks)} chunks")

    create_vector_store(chunks)

    print("Vector store updated successfully")