from fastapi import APIRouter, File, UploadFile
import os

router = APIRouter()

@router.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):
    folder = "uploads"

    # Create folder if not exists
    if not os.path.exists(folder):
        os.makedirs(folder)

    file_path = f"{folder}/{file.filename}"

    # Save the uploaded file
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    return {
        "status": "success",
        "filename": file.filename,
        "file_path": file_path
    }
