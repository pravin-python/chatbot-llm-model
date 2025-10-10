from pydantic import BaseModel, Field , root_validator
from typing import List, Optional , Dict , Any
from datetime import datetime
import json

class Chat(BaseModel):
    message: str = Field(..., min_length=1, max_length=1000)
    response: str = Field(..., min_length=1, max_length=1000)
    timestamp: Optional[datetime] = Field(default_factory=datetime.now)

class ChatRequest(BaseModel):
    user_id: int = Field(..., gt=0)
    message: str = Field(..., min_length=1, max_length=1000)
    product_id: int = Field(..., gt=0)
    product_data : str 
    customer_data : str 
    
class ChatResponse(BaseModel):
    success: bool
    message: str
    data: Optional[List[Chat]] = None

class UserChatsResponse(BaseModel):
    user_id: int
    product_id: int
    chats: List[Chat]
    total_messages: int
