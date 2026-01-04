from fastapi import APIRouter, UploadFile, File, Depends
import tempfile
import shutil
import os
from app.services.transcription_service import transcribe_audio_file
from app.security.service_auth import verify_service_key

router = APIRouter(prefix="/api/v1", tags=["Speech-to-Text"])

@router.post("/stt/transcribe", dependencies=[Depends(verify_service_key)])
async def transcribe(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        shutil.copyfileobj(file.file, tmp)
        temp_path = tmp.name

    try:
        result = transcribe_audio_file(temp_path)
    finally:
        os.remove(temp_path)

    return result
