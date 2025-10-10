import os
import logging
from urllib.parse import quote_plus
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from dotenv import load_dotenv

# ---------------------------------------------------------------------
# Load environment variables from the .env file
# ---------------------------------------------------------------------
load_dotenv()

# ---------------------------------------------------------------------
# Configure logging
# ---------------------------------------------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("database.log"),  # logs saved in database.log
    ]
)
logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------
# Read values from environment variables
# ---------------------------------------------------------------------
DB_ENGINE = os.getenv("DB_ENGINE")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = quote_plus(os.getenv("DB_PASSWORD"))
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

# ---------------------------------------------------------------------
# Construct the async database URL
# ---------------------------------------------------------------------
# Example: postgresql+asyncpg://user:pass@localhost:5432/dbname
DATABASE_URL = f"{DB_ENGINE}://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# ---------------------------------------------------------------------
# Create the async SQLAlchemy engine
# ---------------------------------------------------------------------
engine = create_async_engine(DATABASE_URL, echo=False, future=True)

# ---------------------------------------------------------------------
# Create async session factory
# ---------------------------------------------------------------------
AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)

# ---------------------------------------------------------------------
# Base class for all ORM models
# ---------------------------------------------------------------------
Base = declarative_base()

# ---------------------------------------------------------------------
# FastAPI dependency to get an async DB session
# ---------------------------------------------------------------------
async def get_db():
    """
    Provides an async database session for each request.
    Ensures the connection is closed after use.
    """
    async with AsyncSessionLocal() as session:
        yield session

# ---------------------------------------------------------------------
# Async function to test the database connection
# ---------------------------------------------------------------------
async def test_connection():
    """
    Asynchronously tests and logs the database connection status.
    """
    try:
        async with engine.begin() as conn:
            await conn.run_sync(lambda _: None)  # Simple check
            logger.info("Database connected successfully: %s", conn.engine.url)
    except Exception as e:
        logger.error("Database connection failed: %s", e)

# ---------------------------------------------------------------------
# Optional: Run this file directly to test the connection
# ---------------------------------------------------------------------
if __name__ == "__main__":
    import asyncio
    asyncio.run(test_connection())
