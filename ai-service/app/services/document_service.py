import os

UPLOAD_DIRECTORY = "app/uploads"


def get_uploaded_documents():

    if not os.path.exists(
            UPLOAD_DIRECTORY
    ):
        return []

    return os.listdir(
        UPLOAD_DIRECTORY
    )