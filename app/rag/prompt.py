def build_prompt(context, question):
    """
    Create RAG prompt for the LLM
    """

    prompt = f"""
You are an AI research assistant.

Answer the question using ONLY the provided context.

If the context does not contain the answer, say:
"I could not find the answer in the provided documents."

Context:
{context}

Question:
{question}

Answer:
"""

    return prompt