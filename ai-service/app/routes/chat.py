from fastapi import APIRouter

from app.services.llm_service import ask_llm
from app.services.logger import logger

router = APIRouter()

@router.get("/chat")
def chat(q: str):

    logger.info(
        f"Question received: {q}"
    )

    result = ask_llm(q)

    logger.info(
        f"Response generated in "
        f"{result['response_time']} seconds"
    )

    return {
        "question": q,
        "answer": result["answer"],
        "response_time": result["response_time"]
    }