from app.tts_engine import TTSEngine

engine = TTSEngine()

def synthesize_speech(text: str) -> bytes:
    if not text or not text.strip():
        raise ValueError("Text cannot be empty")
    return engine.synthesize(text)
