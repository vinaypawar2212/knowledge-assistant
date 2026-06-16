import os


UPLOAD_DIRECTORY = "app/uploads"


def save_uploaded_file(
        file_name: str,
        content: bytes
):

    os.makedirs(
        UPLOAD_DIRECTORY,
        exist_ok=True
    )

    file_path = os.path.join(
        UPLOAD_DIRECTORY,
        file_name
    )

    with open(
        file_path,
        "wb"
    ) as file:

        file.write(content)

    return file_path