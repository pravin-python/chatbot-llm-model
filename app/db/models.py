from sqlalchemy import Column, BigInteger, Integer, String, Text, DateTime, Enum, func
import enum
from app.db.base import Base

class ChatRole(enum.Enum):
    user = "user"
    assistant = "assistant"

class ChatLog(Base):
    __tablename__ = "chat_history"

    id = Column(BigInteger, primary_key=True, index=True)
    chat_id = Column(String(255), nullable=False, index=True)  
    role = Column(Enum(ChatRole), nullable=False)               
    content = Column(Text, nullable=False)                     
    model_name = Column(String(100), nullable=False)            
    created_at = Column(DateTime, default=func.now(), nullable=False)
    request_number = Column(Integer, nullable=False)            
