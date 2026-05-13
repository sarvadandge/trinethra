import os
from dotenv import load_dotenv

load_dotenv()

# Ollama Configuration
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:latest")

# Backend Configuration
DEBUG = os.getenv("DEBUG", "False") == "True"
MAX_TRANSCRIPT_LENGTH = 5000  # words
TIMEOUT = 120  # seconds for Ollama request