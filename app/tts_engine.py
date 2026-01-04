# import io
# import numpy as np
# import soundfile as sf

# class TTSEngine:
#     # ... (keep your __init__ the same)

#     def synthesize_stream(self, text: str, chunk_size: int = 4096):
#         # 1. Generate the full waveform
#         wav_data = self.tts.tts(text)
#         wav_arr = np.array(wav_data, dtype=np.float32)

#         # 2. Normalize
#         max_val = np.max(np.abs(wav_arr))
#         if max_val > 0:
#             wav_arr = wav_arr / max_val

#         sample_rate = self.tts.synthesizer.output_sample_rate

#         # 3. Stream the data in chunks
#         # We wrap the wav in a buffer and yield small pieces
#         buffer = io.BytesIO()
#         sf.write(buffer, wav_arr, sample_rate, format="WAV", subtype="PCM_16")
#         buffer.seek(0)

#         while True:
#             chunk = buffer.read(chunk_size)
#             if not chunk:
#                 break
#             yield chunk

import io
import soundfile as sf
from TTS.api import TTS
import numpy as np

class TTSEngine:
    def __init__(self):
        # RECOMMENDATION: Use VITS (End-to-End) instead of Tacotron2. 
        # Tacotron2 is older, slower, and often requires a specific vocoder to not sound static/silent.
        # VITS is faster and produces high-quality audio in one step.
        self.tts = TTS(
            model_name="tts_models/en/ljspeech/vits", 
            progress_bar=False,
            gpu=False # Set to True if you have a GPU in your container
        )

    def synthesize(self, text: str) -> bytes:
        # 1. Generate audio
        # Coqui returns a Python List[float], NOT a numpy array
        wav_data = self.tts.tts(text)

        # 2. Convert to Numpy Array explicitly
        wav_arr = np.array(wav_data, dtype=np.float32)

        # 3. Normalization (Crucial for 16-bit PCM conversion)
        # If values are outside -1.0 to 1.0, sf.write might clip them or produce static.
        # This scales the audio to fit perfectly within the range.
        max_val = np.max(np.abs(wav_arr))
        if max_val > 0:
            wav_arr = wav_arr / max_val

        # 4. Get Sample Rate
        # For VITS, this is usually 22050Hz
        sample_rate = self.tts.synthesizer.output_sample_rate

        # 5. Write to Bytes Buffer
        buffer = io.BytesIO()
        sf.write(buffer, wav_arr, sample_rate, format="WAV", subtype="PCM_16")
        
        # buffer.seek(0)
        audio_content = buffer.getvalue()
        buffer.close()
        return audio_content