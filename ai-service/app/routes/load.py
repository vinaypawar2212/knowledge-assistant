from fastapi import APIRouter

from app.services.knowledge_loader import load_knowledge

router = APIRouter()

@router.post("/load")

def load():

    count = load_knowledge()

    return {
        "loaded_records": count
    }