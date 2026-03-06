from app.rag.generator import generate_answer

question = "What are the key contributions of transformer models?"

answer = generate_answer(question)

print("\nAI Answer:\n")
print(answer)