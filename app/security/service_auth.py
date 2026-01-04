from fastapi import Header, HTTPException
import os

def verify_service_key(x_service_key: str = Header(...)):
    expected = os.getenv("STT_SERVICE_API_KEY")
    if not expected or x_service_key != expected:
        raise HTTPException(status_code=401, detail="Unauthorized service")
