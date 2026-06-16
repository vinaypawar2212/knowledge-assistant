from fastapi import (
    APIRouter,
    UploadFile,
    File
)

from app.services.upload_service import (
    upload_and_ingest
)

router = APIRouter()


@router.post("/upload")
async def upload_pdf(

        file: UploadFile = File(...)
):

    content = await file.read()

    result = upload_and_ingest(
        file.filename,
        content
    )

    return result