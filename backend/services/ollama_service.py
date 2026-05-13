import requests
import json
from typing import Dict, Any
from config import OLLAMA_BASE_URL, OLLAMA_MODEL, TIMEOUT
import logging

logger = logging.getLogger(__name__)

class OllamaService:
    def __init__(self):
        self.base_url = OLLAMA_BASE_URL
        self.model = OLLAMA_MODEL

    def check_connection(self) -> bool:
        """Check if Ollama is running and accessible"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except Exception as e:
            logger.error(f"Ollama connection failed: {e}")
            return False

    def generate(self, prompt: str) -> str:
        """Send prompt to Ollama and get response"""
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.2,
                "top_p": 0.9,
                "top_k": 40,
            }

            response = requests.post(
                f"{self.base_url}/api/generate",
                json=payload,
                timeout=TIMEOUT
            )

            if response.status_code != 200:
                raise Exception(f"Ollama error: {response.text}")

            result = response.json()
            return result.get("response", "")

        except requests.Timeout:
            raise Exception(f"Ollama request timed out after {TIMEOUT}s")
        except Exception as e:
            logger.error(f"Ollama generation failed: {e}")
            raise

    def list_models(self) -> list:
        """Get list of available models"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            if response.status_code == 200:
                data = response.json()
                return [model["name"] for model in data.get("models", [])]
            return []
        except Exception as e:
            logger.error(f"Failed to list models: {e}")
            return []