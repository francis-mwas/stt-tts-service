import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

class Settings:
    STT_MODEL = os.getenv("STT_MODEL", "base")
    MAX_AUDIO_DURATION = int(os.getenv("MAX_AUDIO_DURATION", 15))
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
