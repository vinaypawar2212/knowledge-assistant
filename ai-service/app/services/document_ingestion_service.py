from app.services.pdf_service import read_pdf
from app.services.chunk_service import create_chunks

from app.services.embedding_service import create_embedding
from app.services.chroma_service import get_collection

def ingest_pdf(file_path: str):

    text = read_pdf(file_path)

    chunks = create_chunks(text)

    collection = get_collection()

    for index, chunk in enumerate(chunks):

        embedding = create_embedding(chunk)

        collection.add(
            ids=[str(index)],
            documents=[chunk],
            embeddings=[embedding]
        )

    return len(chunks)