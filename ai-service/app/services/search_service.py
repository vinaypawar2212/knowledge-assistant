from app.services.embedding_service import create_embedding
from app.services.chroma_service import get_collection

def search(query: str):

    collection = get_collection()

    query_embedding = create_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=3
    )

    return results