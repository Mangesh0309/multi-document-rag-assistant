from app.ingestion.pdf_loader import load_pdf
from app.ingestion.chunking import chunk_documents

docs = load_pdf("data/raw_pdfs/sample_paper.pdf")

print("Pages:", len(docs))

chunks = chunk_documents(docs)

print("Chunks:", len(chunks))

print("\nSample chunk:\n")
print(chunks[0].page_content[:300])