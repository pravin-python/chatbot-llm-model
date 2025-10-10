import json
import logging , traceback
from typing import List, Optional, Union , Any , Dict
from app.core import redis_manager
from datetime import datetime
from app.config import settings
from app.services.response_generator import response_generator
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.db.base import AsyncSessionLocal
from app.db.models import ChatLog , ChatRole

logger = logging.getLogger(__name__)

class CacheService:
    
    async def process_and_store_chat(self, user_id: int, message: str, product_id: int , product_data_str : str , customer_data_str : str ) -> dict:
        """
        Main function: Process message and store with generated response
        """
        try:    
            chat_id = f"{user_id}-{product_id}"
            existing_chats = await self.get_chats(user_id, product_id)
            # Determine request_number for this conversation
            
            if existing_chats:
                next_request_number = max(c["request_number"] for c in existing_chats) + 1
            else:
                next_request_number = 1
            response = await response_generator.generate_response(
                message=message,
                user_id=user_id,
                product_id=product_id,
                chat_history=existing_chats,
                product_data_str = product_data_str,
                customer_data_str = customer_data_str,
            )
            print(response)
            
            # 3️⃣ Store user message
            async with AsyncSessionLocal() as db:  
                user_chat = ChatLog(
                    chat_id=chat_id,
                    role=ChatRole.user,
                    content=message,
                    model_name="user_input",
                    request_number=next_request_number,
                )

                db.add(user_chat)
                await db.commit()
                logger.info(f"Stored chat messages for user {user_id}, product {product_id} in DB.")

            # 3. Create chat object
            chat_data = {
                "message": message,
                "response": response,
                "timestamp": datetime.now().isoformat()
            }
            
            # 4. Store chat with all logic
            success = await self.set_chat(user_id, chat_data, product_id, request_number = next_request_number)
            
            if success:
                return {
                    "success": True,
                    "chat": chat_data,
                    "total_messages": len(existing_chats) + 1
                }
            else:   
                return {"success": False, "error": "Failed to store chat"}
                
        except Exception as e:
        # Log full traceback to identify the root cause
            logger.error(f"Error in process_and_store_chat: {e}\n{traceback.format_exc()}")
            return {"success": False, "error": str(e)}
    
    async def set_chat(self, user_id: int, chat: dict, product_id: int , request_number : int) -> bool:
        '''
        Storing the reponse of the ai model in the database with the necessary details

        '''
        try:
            
            # store in DB the response of assistant
            async with AsyncSessionLocal() as db:
                chat_entry = ChatLog(
                chat_id=f"{user_id}-{product_id}",
                role=ChatRole.assistant,  # or user depending
                content=chat["response"],
                model_name="ai_model",
                request_number=request_number
            )
            db.add(chat_entry)
            await db.commit()

            logger.info(f"Chat stored successfully for user {user_id}, product {product_id}.")
            return True

        except Exception as e:
            logger.error(f"Error storing chat: {e}\n{traceback.format_exc()}")
            return False
    
    async def get_chats(self, user_id: int, product_id: int) -> List[dict]:
        """
        Fetch previous chat messages for a given user and product directly from the database.
        """
        try:
            chat_id = f"{user_id}-{product_id}"

            async with AsyncSessionLocal() as db:
                result = await db.execute(
                select(ChatLog)
                .where(ChatLog.chat_id == chat_id)
                .order_by(ChatLog.created_at.asc())
                )
                db_chats = result.scalars().all()

                chats = [
                    {
                        "role": chat.role.value,
                        "content": chat.content,
                        "model_name": chat.model_name,
                        "timestamp": chat.created_at.isoformat(),
                        "request_number":chat.request_number,
                    }
                    for chat in db_chats
                ]

                logger.info(f"Fetched {len(chats)} chats for user {user_id}, product {product_id}")
                return chats

        except Exception as e:
            logger.error(f"Error fetching chats from DB: {e}")
            return []
    
    async def get_user_products(self, user_id: int) -> List[int]:
        """Retrieve list of product IDs for a user"""
        try:
            cache = redis_manager.get_backend()
            user_keys_key = f"user:{user_id}:keys"
            
            raw = await cache.get(user_keys_key)
            if raw:
                try:
                    return json.loads(raw)
                except (json.JSONDecodeError, TypeError):
                    return []
            return []
            
        except Exception as e:
            logger.error(f"Error retrieving user products: {e}")
            return []
    
    async def _manage_user_keys(self, cache, user_keys_key: str, product_id: int, user_id: int):
        """Manage the list of product keys for a user (max 5 products)"""
        keys_list = await cache.get(user_keys_key)
        
        if keys_list:
            try:
                keys_list = json.loads(keys_list)
            except (json.JSONDecodeError, TypeError):
                keys_list = []
        else:
            keys_list = []
        
        if product_id not in keys_list:
            keys_list.append(product_id)
            
            # Keep only last 5 products (FIFO)
            if len(keys_list) > settings.max_products_per_user:
                oldest_key = keys_list.pop(0)  # Remove first (oldest)
                await cache.clear(key=f"{user_id}_{oldest_key}")
                logger.info(f"Removed oldest product {oldest_key} for user {user_id}")
        
        await cache.set(
            user_keys_key, 
            json.dumps(keys_list), 
            expire=settings.cache_expire_time
        )

cache_service = CacheService()
