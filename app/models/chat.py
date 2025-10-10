from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class Chat(BaseModel):
    message: str
    response: str
    timestamp: Optional[datetime] = Field(default_factory=datetime.now)

class ChatRequest(BaseModel):
    user_id: int = Field(..., gt=0)
    message: str
    product_id: int = Field(..., gt=0)
    product_data : str 
    customer_data : str 
    
class ChatResponse(BaseModel):
    success: bool
    message: str
    data: Chat

class UserChatsResponse(BaseModel):
    user_id: int
    product_id: int
    chats: List[Chat]
    total_messages: int
