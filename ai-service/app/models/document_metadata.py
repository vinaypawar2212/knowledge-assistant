from dataclasses import dataclass


@dataclass
class DocumentMetadata:

    document_id: str
    file_name: str
    chunk_number: int
    ingestion_time: str