import uuid
from datetime import datetime

from app.models.document_metadata import DocumentMetadata


def create_metadata(
        file_name: str,
        chunk_number: int
):

    return DocumentMetadata(
        document_id=str(uuid.uuid4()),
        file_name=file_name,
        chunk_number=chunk_number,
        ingestion_time=datetime.utcnow().isoformat()
    )