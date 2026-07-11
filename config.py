import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Settings:
    # LLM Configuration
    API_KEY = os.getenv("LLM_API_KEY")
    BASE_URL = os.getenv("LLM_BASE_URL")
    MODEL = os.getenv("LLM_MODEL")


settings = Settings()