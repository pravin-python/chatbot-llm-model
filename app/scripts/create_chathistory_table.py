"""
Script: create_chathistory_table.py
Purpose: Asynchronously create all database tables defined in models.py using SQLAlchemy ORM.
"""

import asyncio
from app.db.base import Base, engine, test_connection
from app.db import models  # ensures models are registered in Base.metadata


async def create_tables():
    """Asynchronously creates all tables defined in models.py."""
    try:
        # Test DB connection
        await test_connection()

        print("Creating tables in the database...")

        # Create tables asynchronously
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)

        print("Tables created successfully!")
    except Exception as e:
        print("Error creating tables:", e)


if __name__ == "__main__":
    asyncio.run(create_tables())
