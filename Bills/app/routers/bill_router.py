import os
import tempfile
from fastapi import APIRouter, File, UploadFile, Form
from app.pipeline.pipeline import process_bills

router = APIRouter()

@router.post("/extract")
async def extract_bill(
    customer_id: str = Form("UNKNOWN"),
    file: UploadFile = File(...)
):
    ext = os.path.splitext(file.filename)[1] or ".jpg"

    with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    result = process_bills([tmp_path], customer_id)

    return {
        "file_name": file.filename,
        "result": result[0]
    }
