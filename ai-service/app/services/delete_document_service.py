import os

UPLOAD_DIRECTORY = "app/uploads"


def delete_document(
        file_name: str
):

    file_path = os.path.join(
        UPLOAD_DIRECTORY,
        file_name
    )

    if not os.path.exists(
            file_path
    ):
        return False

    os.remove(file_path)

    return True