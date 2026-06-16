from fastapi import APIRouter

from app.services.rag_service import ask_rag

router = APIRouter()

@router.get("/rag")

def rag(q: str):

    result = ask_rag(q)

    return result