from langchain_google_genai import ChatGoogleGenerativeAI

from app.core.config import settings


def get_llm():
    """Create and return our gemini chat model"""

    if not settings.GOOGLE_API_KEY:
        raise ValueError("GOOGLE_API_KEY is missing from .env")

    if not settings.GEMINI_MODEL:
        raise ValueError("GEMINI_MODEL is missing from .env")

    llm = ChatGoogleGenerativeAI(
        model= settings.GEMINI_MODEL,
        google_api_key = settings.GOOGLE_API_KEY,
        timeout=30,
        max_retries=0,
    )

    return llm