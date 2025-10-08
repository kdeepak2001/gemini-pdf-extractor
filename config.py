"""Configuration with validation."""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """App configuration."""
    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")
    MODEL_NAME = MODEL_NAME = "gemini-2.5-flash"
    MAX_FILE_SIZE_MB = 10
    TEMPERATURE = 0.3
    MAX_OUTPUT_TOKENS = 2000
    
    @classmethod
    def validate(cls):
        if not cls.GOOGLE_API_KEY:
            raise ValueError("❌ GOOGLE_API_KEY not found. Add it to .env file.")
        return True
