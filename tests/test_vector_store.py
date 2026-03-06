from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunking import chunk_documents
from app.retrieval.vector_store import create_vector_store

docs = load_pdf("data/raw_pdfs/sample_paper.pdf")

chunks = chunk_documents(docs)

vector_store = create_vector_store(chunks)

print("Vector store created successfully")
print("Total chunks stored:", len(chunks))