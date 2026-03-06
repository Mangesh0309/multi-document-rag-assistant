from langchain_community.embeddings import HuggingFaceEmbeddings


def get_embedding_model():
    """
    Load sentence transformer embedding model
    """

    embedding_model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embedding_model