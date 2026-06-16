from fastapi import APIRouter

from app.services.delete_document_service import (
    delete_document
)

router = APIRouter()


@router.delete("/documents/{file_name}")
def remove_document(
        file_name: str
):

    deleted = delete_document(
        file_name
    )

    return {
        "deleted": deleted
    }