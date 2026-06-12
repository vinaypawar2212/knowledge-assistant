from fastapi import APIRouter

from app.services.document_ingestion_service import ingest_pdf

router = APIRouter()

@router.post("/ingest")

def ingest():

    chunks = ingest_pdf(
        "app/documents/spring-boot-guide.pdf"
    )

    return {
        "chunks_created": chunks
    }