from app.coop_stt_engine import WhisperEngine

engine = WhisperEngine()

def transcribe_audio_file(audio_path: str):
    return engine.transcribe(audio_path)
