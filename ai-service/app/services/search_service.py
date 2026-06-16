from app.services.embedding_service import create_embedding
from app.services.chroma_service import get_collection


def search(
        query: str,
        limit: int = 3
):

    collection = get_collection()

    query_embedding = create_embedding(query)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=limit
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    response = []

    for document, metadata in zip(
            documents,
            metadatas
    ):

        response.append(
            {
                "document": document,
                "metadata": metadata
            }
        )

    return response