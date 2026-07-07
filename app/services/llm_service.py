from langchain_google_genai import ChatGoogleGenerativeAI

from app.core.config import settings


class LLMService:
    """
    Wrapper around the Gemini language model.
    """

    def __init__(self) -> None:
        self._llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=settings.gemini_api_key,
            temperature=0.2,
        )

    @property
    def model(self) -> ChatGoogleGenerativeAI:
        """
        Return the configured Gemini model.
        """
        return self._llm