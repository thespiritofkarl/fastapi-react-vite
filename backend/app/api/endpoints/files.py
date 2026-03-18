import uuid
from typing import Any
from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse

from app.services.storage import StorageService

router = APIRouter()

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)) -> Any:
    """
    Upload a file to Google Cloud Storage.
    Returns the generated filename to be used for downloading later.
    """
    try:
        # Generate a unique filename to avoid overwriting existing files
        original_filename = file.filename or "unknown_file"
        unique_filename = f"{uuid.uuid4()}_{original_filename}"

        # Upload the file stream
        uploaded_name = StorageService.upload_file(
            file.file,
            destination_blob_name=unique_filename,
            content_type=file.content_type or "application/octet-stream"
        )

        return {"filename": uploaded_name, "original_filename": original_filename}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/download/{filename:path}")
async def get_download_url(filename: str) -> Any:
    """
    Generate a signed URL to download a file from Google Cloud Storage.
    """
    try:
        url = StorageService.generate_download_signed_url(blob_name=filename)
        return {"download_url": url}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
