from fastapi import APIRouter

from app.services.document_service import (
    get_uploaded_documents
)

router = APIRouter()


@router.get("/documents")
def documents():

    return {
        "documents":
            get_uploaded_documents()
    }