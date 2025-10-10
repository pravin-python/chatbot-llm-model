from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://user:password@localhost:5432/mydb"
    max_messages_per_chat: int = 5
    max_products_per_user: int = 5

    # Database settings (Optional, defaults from env)
    db_engine: Optional[str]
    db_user: Optional[str]
    db_password: Optional[str]
    db_host: Optional[str]
    db_port: Optional[str]
    db_name: Optional[str]

    class Config:
        env_file = ".env"


settings = Settings()