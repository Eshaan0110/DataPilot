import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Application configuration"""

    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL", "")

settings = Settings()