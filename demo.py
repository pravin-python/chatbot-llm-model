import logging
from typing import List
from datetime import datetime
from sqlalchemy.orm import Session
from app.db.base import SessionLocal
from app.db.models import ChatLog, ChatRole
from app.services.response_generator import response_generator

# Configure terminal logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)


class CacheService:
    """
    Handles chat fetching and storing directly in the database.
    """

    def get_chats(self, user_id: int, product_id: int) -> List[dict]:
        """
        Fetch previous chat messages for a given user and product directly from the database.
        """
        try:
            chat_id = f"{user_id}_{product_id}"
            with SessionLocal() as db:
                db_chats = (
                    db.query(ChatLog)
                    .filter(ChatLog.chat_id == chat_id)
                    .order_by(ChatLog.created_at.asc())
                    .all()
                )

                chats = [
                    {
                        "role": chat.role.value,
                        "content": chat.content,
                        "model_name": chat.model_name,
                        "timestamp": chat.created_at.isoformat(),
                    }
                    for chat in db_chats
                ]

                logger.info(f"Fetched {len(chats)} chats for user {user_id}, product {product_id}")
                return chats

        except Exception as e:
            logger.error(f"Error fetching chats from DB: {e}")
            return []

    async def process_and_store_chat(self, user_id: int, message: str, product_id: int) -> dict:
        """
        1️⃣ Fetch previous chats
        2️⃣ Generate response
        3️⃣ Store both user message and assistant response in the database
        """
        try:
            chat_id = f"{user_id}_{product_id}"

            # 1️⃣ Fetch previous chat history
            existing_chats = self.get_chats(user_id, product_id)

            # 2️⃣ Generate response using AI model
            response = await response_generator.generate_response(
                message=message,
                user_id=user_id,
                product_id=product_id,
                chat_history=existing_chats
            )

            # 3️⃣ Store both user message and AI response in DB
            with SessionLocal() as db:
                # Store user message
                user_chat = ChatLog(
                    chat_id=chat_id,
                    role=ChatRole.user,
                    content=message,
                    model_name="user_input",
                    request_number=len(existing_chats) + 1,
                )
                db.add(user_chat)

                # Store assistant response
                assistant_chat = ChatLog(
                    chat_id=chat_id,
                    role=ChatRole.assistant,
                    content=response,
                    model_name="ai_model",
                    request_number=len(existing_chats) + 2,
                )
                db.add(assistant_chat)

                db.commit()
                logger.info(f"Stored chat messages for user {user_id}, product {product_id} in DB.")

            # 4️⃣ Prepare return response
            chat_data = {
                "message": message,
                "response": response,
                "timestamp": datetime.now().isoformat(),
            }

            return {
                "success": True,
                "chat": chat_data,
                "total_messages": len(existing_chats) + 2,
            }

        except Exception as e:
            logger.error(f"Error in process_and_store_chat: {e}")
            return {"success": False, "error": str(e)}


# Global instance
cache_service = CacheService()
