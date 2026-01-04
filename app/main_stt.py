from fastapi import FastAPI
# from app.routes.stt_routes import router
from app.routes.coop_stt_routes import router as coop_stt_router

app = FastAPI(title="Coop STT Service")

app.include_router(coop_stt_router)

@app.get("/health")
def health():
    return {"status": "UP"}
