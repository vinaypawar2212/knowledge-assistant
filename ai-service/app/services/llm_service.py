import time

from langchain_ollama import ChatOllama

from app.prompt.system_prompt import SYSTEM_PROMPT

llm = ChatOllama(
    model="qwen3"
)

def ask_llm(question: str):

    start_time = time.time()

    prompt = f"""
    {SYSTEM_PROMPT}

    User Question:
    {question}
    """

    response = llm.invoke(prompt)

    end_time = time.time()

    response_time = round(
        end_time - start_time,
        2
    )

    return {
        "answer": response.content,
        "response_time": response_time
    }