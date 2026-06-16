from langchain_ollama import ChatOllama

from app.services.search_service import search
from app.services.context_service import build_context


llm = ChatOllama(
    model="qwen3"
)


def ask_rag(question: str):

    search_results = search(question)

    context = build_context(
        search_results
    )

    prompt = f"""
You are an enterprise knowledge assistant.

Rules:

1. Use ONLY provided context.
2. Do not hallucinate.
3. If answer is missing say:
   Answer not found in knowledge base.
4. Keep answers concise.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    return {
        "question": question,
        "answer": response.content,
        "sources": search_results
    }