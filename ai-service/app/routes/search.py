from fastapi import APIRouter

from app.services.search_service import search

router = APIRouter()

@router.get("/search")
def search_documents(q: str):

    results = search(q)

    return results