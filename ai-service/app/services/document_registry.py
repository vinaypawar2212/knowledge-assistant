ingested_documents = set()


def already_ingested(file_name: str):

    return file_name in ingested_documents


def register_document(file_name: str):

    ingested_documents.add(file_name)