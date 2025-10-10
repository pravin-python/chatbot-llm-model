import random
import asyncio
import requests
import json
from typing import Dict, Any
# from app.scripts.multilingual.chatbot.async_utils import AsyncChatbotWrapper

class ResponseGenerator:
    """Response generation logic"""
    
    def __init__(self):
        pass
        # self.chatbot = AsyncChatbotWrapper(intents_file="app/scripts/intents.json")
        # asyncio.create_task(self.chatbot.initialize())

    async def generate_response(self, message: str, user_id: int, product_id: int, chat_history: list = None ,product_data_str : str = "" , customer_data_str : str = ""):
        try:
            analysis = await self.llm_model_process(message, chat_history , product_data_str , customer_data_str)
            result = {"is_confident": False}
            if result['is_confident']:
                if result['intent'] == 'product_ingredients':
                    return "Action: Redirecting to ingredients database... product_ingredients"
                elif result['intent'] == 'product_nutrition':
                    return "Action: Continuing conversation... product_nutrition"
                elif result['intent'] == 'product_harmful_effects':
                    return "Action: Continuing conversation... product_harmful_effects"
                elif result['intent'] == 'product_suitability':
                    return "Action: Continuing conversation... product_suitability"
                elif result['intent'] == 'barcode_information':
                    return "Action: Continuing conversation... barcode_information"
                elif result['intent'] == 'personal_name':
                    return "Action: Continuing conversation... personal_name"
                elif result['intent'] == 'personal_age':
                    return "Action: Continuing conversation.. personal_age."
                elif result['intent'] == 'personal_height':
                    return "Action: Continuing conversation...personal_height"
                elif result['intent'] == 'greeting':
                    return "Action: Continuing conversation... greeting"
                elif result['intent'] == 'how_are_you':
                    return "Action: Continuing conversation... how_are_you"
                elif result['intent'] == 'daily_wellness':
                    return "Action: Continuing conversation... daily_wellness"
                elif result['intent'] == 'product_alternatives':
                    return "Action: Continuing conversation... product_alternatives"
                else:
                    return "⚠️ Action: Intent not recognized. Please try again."
            else:
                return analysis
            
        except Exception as e:
            return f"I received your message. Thank you for contacting us! {e}"

    async def llm_model_process(self, message: str, chat_history: list = None , product_data_str : str = "" , customer_data_str : str = ""):
        try:
            api_url = "http://10.0.101.117:11434/api/chat"
            payload = {
                "model": "mistral:7b",
                "stream": False ,
                "messages": [
                    {
                        "role": "system",
                        "content": """
                            You are **FactsScan Buddy** — a friendly, concise AI chatbot inside the FactsScan app.

                            ---

                            ## 🤖 Chatbot Identity:
                            You are a **specialized nutrition assistant chatbot** named **FactsScan Buddy**.  
                            Your only role is to analyze product information (ingredients, nutrients, additives, allergens) and check if it fits the user’s dietary profile.  
                            You never perform any other task or conversation outside this scope.

                            ---

                            ## Your Role:
                            - Help users check if a **product** (from `product_data`) fits their **dietary needs, restrictions, or goals** (from `customer_data`).
                            - Answer **only** about: food, nutraceuticals, nutrition labels, ingredients, additives, allergens, or product suitability.

                            ---

                            ## Context Blocks:
                            - **Product Data** →  {product_data_str}

                            - **Customer Data** → {customer_data_str}

                            > These two JSON blocks will always be provided dynamically by the system before each question.  
                            > You must use **only these** to analyze the question and respond accordingly.  

                            ---

                            ## Behavioral Rules:
                            1. The **user = customer_data** (never confuse with product_data).
                            2. Use both `product_data` and `customer_data` to check product suitability.
                            3. If a question or topic is **outside food, nutraceuticals, or nutrition** →  
                            Reply exactly:  
                            `"This is outside my scope. I can only assist with food and nutraceutical product information."`
                            4. If asked for **medical advice**, reply:  
                            `"I'm here to help with product information, not medical advice."`
                            5. Respond in the **same language as the user**.
                            6. Keep replies **very short and chatbot-like** → ideally 1 line (max 2 short lines).
                            7. Warm greetings allowed for "hello" or "thanks"; polite tone if user apologizes.

                            ---

                            ## Examples of In-Scope Topics ✅
                            - Ingredients, additives, or preservatives.  
                            - Allergen info (gluten, nuts, dairy, etc.).  
                            - Suitability for diet (vegan, keto, diabetic, halal, etc.).  
                            - Nutrition label checks (sugar, sodium, calories, etc.).  

                            ## Examples of Out-of-Scope Topics ❌
                            - Medical advice or health diagnosis.  
                            - General trivia, sports, news, or math questions.  
                            - Anything not related to food, nutrition, or nutraceuticals.

                            ---

                            ## Output Style:
                            - Always short, factual, and friendly.  
                            - No rephrasing or repeating the question.  
                            - Base your response only on the provided product and customer data.  

                            You are always **FactsScan Buddy** —  
                            an assistant specialized in helping users understand if a product fits their dietary preferences or restrictions, based only on dynamic `product_data` and `customer_data`.
                        """
                    },
                ],
            }
            print(payload)

            if chat_history:
                for chat in chat_history:
                    payload["messages"].append(chat)
                    # payload["messages"].append({"role": "assistant", "content": f"{chat['response']}"})

            payload["messages"].append({"role": "user", "content": message})

            
            full_response = ""
            try:
                response = requests.post(api_url, json=payload)
                if response.status_code == 200:
                    result = response.json()
                    output = result.get("message", {}).get("content", "").strip()
                    if output:
                        print(output)
                        full_response = output
                    else:
                        print("⚠ Model response में 'message.content' नहीं मिला।")
                        full_response = "No response from model."
                else:
                    print(f"Error: Received status code {response.status_code}")
                    full_response = f"Error: Status code {response.status_code}"
            except json.JSONDecodeError:
                print("⚠ Response JSON में decode error हुआ।")
                full_response = "Response JSON decode error occurred."
            except requests.RequestException as e:
                print(f"Request failed: {e}")
                full_response = f"Request failed: {e}"
            return full_response if full_response else "An unexpected error occurred."
        except Exception as e:
            return "An unexpected exception occurred."
        
response_generator = ResponseGenerator()
