from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from app.rag.prompt import build_prompt
from app.retrieval.retriever import retrieve_documents
from app.retrieval.reranker import rerank_documents

model_name = "google/flan-t5-base"

tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSeq2SeqLM.from_pretrained(model_name)


def generate_answer(question):

    docs = retrieve_documents(question, k=20)

    docs = rerank_documents(question, docs)

    # Build context
    context = "\n\n".join([doc.page_content[:500] for doc in docs])

    prompt = build_prompt(context, question)

    inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)

    outputs = model.generate(**inputs, max_new_tokens=200)

    answer = tokenizer.decode(outputs[0], skip_special_tokens=True)

    # Collect sources
    sources = []
    for doc in docs:
        title = doc.metadata.get("title", "Unknown Paper")
        page = doc.metadata.get("page", "Unknown Page")

        sources.append(f"{title} (Page {page})")

    sources = list(set(sources))  # remove duplicates

    source_text = "\n".join(sources)

    final_output = f"""
Answer:
{answer}

Sources:
{source_text}
"""

    return final_output