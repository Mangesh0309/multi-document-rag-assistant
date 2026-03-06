from app.retrieval.retriever import retrieve_documents

query = "What are the main contributions of transformer models?"

results = retrieve_documents(query)

print("Retrieved Metadata:\n")

for doc in results:
    print(doc.metadata)