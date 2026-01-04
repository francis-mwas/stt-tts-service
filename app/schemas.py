from pydantic import BaseModel

class TranscriptionResponse(BaseModel):
    text: str
    confidence: float
    language: str
