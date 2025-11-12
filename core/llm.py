from typing import Optional, List
import openai
from .config import settings

class LLMProvider:
    def __init__(self):
        openai.api_key = settings.openai_api_key
        self.model = settings.openai_model_name

    def get_chat_completion(self, messages: List[dict], temperature: float = 0.7) -> Optional[str]:
        """Get chat completion from OpenAI"""
        try:
            response = openai.ChatCompletion.create(
                model=self.model,
                messages=messages,
                temperature=temperature
            )
            return response.choices[0].message["content"]
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return None

    def get_embeddings(self, text: str) -> Optional[List[float]]:
        """Get embeddings from OpenAI"""
        try:
            response = openai.Embedding.create(
                input=text,
                model="text-embedding-ada-002"
            )
            return response["data"][0]["embedding"]
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return None

    def batch_get_embeddings(self, texts: List[str]) -> Optional[List[List[float]]]:
        """Batch get embeddings from OpenAI"""
        try:
            response = openai.Embedding.create(
                input=texts,
                model="text-embedding-ada-002"
            )
            return [item["embedding"] for item in response["data"]]
        except Exception as e:
            print(f"OpenAI API error: {e}")
            return None