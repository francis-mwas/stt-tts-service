from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.routes.coop_tts_routes import router as tts_router
import logging

# Set up logging for the Lead Engineer to track issues
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("CoopVerboh")

app = FastAPI(title="Coop TTS Service")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition", "Content-Length", "Accept-Ranges"]
)

# --- GLOBAL EXCEPTION HANDLER ---
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    # Log the full error for debugging
    logger.error(f"Global Error Caught: {str(exc)}", exc_info=True)
    
    return JSONResponse(
        status_code=500,
        content={
            "status": "ERROR",
            "message": "An internal error occurred in the TTS Engine.",
            "detail": str(exc) if app.debug else "Internal Server Error"
        }
    )

app.include_router(tts_router)

@app.get("/health")
def health():
    return {"status": "UP"}