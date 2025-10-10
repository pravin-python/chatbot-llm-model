from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.db.base import engine
from app.routers import chat
from app.config import settings
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting up...")
    async with engine.begin() as conn:
        # You can run migrations or check tables here if needed
        # await conn.run_sync(Base.metadata.create_all)
        logger.info("Database connection established.")
    yield
    # Shutdown
    logger.info("Shutting down...")
    await engine.dispose()
    logger.info("Database connection closed.")

app = FastAPI(
    title="Chat Cache API",
    description="FastAPI application for caching chat messages with Redis",
    version="1.0.0",
    lifespan=lifespan
)

# Include routers
app.include_router(chat.router)

@app.get("/")
async def read_root():
    return {
        "message": "Chat Cache API is running!",
        "version": "1.0.0",
        "status": "healthy"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "redis": "connected"}
