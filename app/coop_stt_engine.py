# app/coop_stt_engine.py
import math
import logging
from faster_whisper import WhisperModel

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class WhisperEngine:
    def __init__(self):
        self.model = WhisperModel(
            "base",
            device="cpu",
            compute_type="int8"
        )

    def transcribe(self, audio_path: str):
        # Transcribe
        segments, info = self.model.transcribe(audio_path)

        # Extract full text from info.text if available
        text = getattr(info, "text", None)
        if not text:
            # fallback: combine segments if info.text missing
            text_parts = []
            for seg in segments:
                seg_text = getattr(seg, "text", getattr(seg, "content", ""))
                text_parts.append(seg_text)
            text = " ".join(text_parts).strip()

        # Log segments for debugging
        logger.info("Transcription segments raw data:")
        for i, seg in enumerate(segments):
            logger.info("Segment %d raw: %s", i, seg.__dict__)

        language = getattr(info, "language", "unknown")

        # Compute confidence from avg_logprob if available
        logprobs = [getattr(seg, "avg_logprob", None) for seg in segments if hasattr(seg, "avg_logprob")]
        if logprobs:
            avg_logprob = sum(logprobs) / len(logprobs)
            confidence = 1 / (1 + math.exp(-avg_logprob))  # sigmoid mapping
        else:
            confidence = 0.9  # fallback

        return {
            "text": text,
            "language": language,
            "confidence": round(confidence, 2)
        }
