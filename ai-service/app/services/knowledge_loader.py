from app.services.embedding_service import create_embedding
from app.services.chroma_service import get_collection

def load_knowledge():

    collection = get_collection()

    with open(
        "app/data/knowledge.txt",
        "r",
        encoding="utf-8"
    ) as file:

        lines = file.readlines()

    for index, line in enumerate(lines):

        line = line.strip()

        if not line:
            continue

        vector = create_embedding(line)

        collection.add(
            ids=[str(index)],
            documents=[line],
            embeddings=[vector]
        )

    return len(lines)