import os

from app.services.pdf_service import read_pdf
from app.services.chunk_service import create_chunks

from app.services.embedding_service import create_embedding
from app.services.chroma_service import get_collection

from app.services.metadata_service import create_metadata

from app.services.document_registry import (
    already_ingested,
    register_document
)


def ingest_pdf(file_path: str):

    file_name = os.path.basename(file_path)

    if already_ingested(file_name):

        return {
            "status": "already_ingested",
            "chunks_created": 0
        }

    text = read_pdf(file_path)

    chunks = create_chunks(text)

    collection = get_collection()

    for index, chunk in enumerate(chunks):

        embedding = create_embedding(chunk)

        metadata = create_metadata(
            file_name=file_name,
            chunk_number=index
        )

        collection.add(
            ids=[metadata.document_id],

            documents=[chunk],

            embeddings=[embedding],

            metadatas=[
                {
                    "file_name": metadata.file_name,
                    "chunk_number": metadata.chunk_number,
                    "ingestion_time":
                        metadata.ingestion_time
                }
            ]
        )

    register_document(file_name)

    return {
        "status": "success",
        "chunks_created": len(chunks)
    }