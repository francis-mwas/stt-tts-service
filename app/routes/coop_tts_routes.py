from fastapi import APIRouter, Form, Depends, HTTPException
from fastapi.responses import Response
from app.services.tts_service import engine
from app.security.service_auth import verify_service_key

router = APIRouter(
    prefix="/api/v1/tts",
    tags=["Text-to-Speech"]
)

# Singleton provider
def get_tts_engine():
    return engine

@router.post("/synthesize", dependencies=[Depends(verify_service_key)])
async def synthesize(
    text: str = Form(...),
    tts_engine = Depends(get_tts_engine)
):
    if not text or not text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    # Generate full WAV bytes
    audio_bytes = tts_engine.synthesize(text)

    return Response(
        content=audio_bytes,
        media_type="audio/wav",
        headers={
                "Content-Disposition": "inline; filename=tts.wav",
                "Content-Length": str(len(audio_bytes)),
                "Accept-Ranges": "bytes",
                # Crucial for Browser Players: Allows the browser to see the headers it needs to play audio
                "Access-Control-Expose-Headers": "Content-Disposition, Content-Length, Accept-Ranges",
                # Keeps the connection alive for the data transfer
                "Connection": "keep-alive"
            }
    )
