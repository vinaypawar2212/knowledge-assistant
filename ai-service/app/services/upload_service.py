from app.services.file_storage_service import (
    save_uploaded_file
)

from app.services.document_ingestion_service import (
    ingest_pdf
)


def upload_and_ingest(
        file_name: str,
        content: bytes
):

    file_path = save_uploaded_file(
        file_name,
        content
    )

    result = ingest_pdf(
        file_path
    )

    return {
        "file_name": file_name,
        "file_path": file_path,
        "ingestion_result": result
    }