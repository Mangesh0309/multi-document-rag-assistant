from langchain_community.vectorstores import Chroma
from app.core.embeddings import get_embedding_model


def load_vector_store():
    """
    Load existing Chroma vector database
    """

    embedding_model = get_embedding_model()

    vector_store = Chroma(
        persist_directory="data/vector_store",
        embedding_function=embedding_model
    )

    return vector_store


def retrieve_documents(query, k=5):
    """
    Retrieve top-k relevant document chunks
    """

    vector_store = load_vector_store()

    results = vector_store.similarity_search(query, k=k)

    return results