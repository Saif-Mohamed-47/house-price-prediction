from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from backend.app.core.config import settings
from backend.app.api.routes import prediction
from backend.app.services.inference import model_service
from backend.app.utils.logging_config import setup_logging, logger

@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    logger.info("Loading ML model at startup...")
    model_service.load_model()
    logger.info("ML model loaded successfully.")
    yield
    logger.info("Shutting down application...")

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(prediction.router, prefix=settings.API_V1_STR, tags=["prediction"])

@app.get("/health")
def health_check():
    return {"status": "ok"}
