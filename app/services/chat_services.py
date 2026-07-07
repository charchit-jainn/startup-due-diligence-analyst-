from app.prompts.prompts import RAG_PROMPT
from app.rag.retriever import Retriever
from app.services.llm_service import LLMService


class ChatService:
    """
    Handles Retrieval-Augmented Generation (RAG) chat.
    """

    def __init__(self) -> None:
        self.retriever = Retriever()
        self.llm = LLMService().model

    def ask(self, question: str) -> str:
        """
        Retrieve relevant context and generate an answer.
        """

        documents = self.retriever.retrieve(question)

        context = "\n\n".join(
            document.page_content
            for document in documents
        )

        prompt = RAG_PROMPT.invoke(
            {
                "context": context,
                "question": question,
            }
        )

        response = self.llm.invoke(prompt)

        return response.content