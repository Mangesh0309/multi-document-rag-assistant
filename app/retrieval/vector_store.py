from langchain_community.vectorstores import Chroma
from app.core.embeddings import get_embedding_model


def create_vector_store(chunks):
    """
    Create Chroma vector database from document chunks
    """

    embedding_model = get_embedding_model()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="data/vector_store"
    )

    vector_store.persist()

    return vector_store