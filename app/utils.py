import os
import uuid

def save_temp_audio(file_bytes: bytes) -> str:
    filename = f"temp_{uuid.uuid4()}.wav"
    with open(filename, "wb") as f:
        f.write(file_bytes)
    return filename

def delete_file(path: str):
    if os.path.exists(path):
        os.remove(path)
