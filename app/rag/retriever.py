from langchain_core.documents import Document

from app.rag.vector_store import VectorStore


class Retriever:
    """
    Retrieves relevant document chunks from the vector database.
    """

    def __init__(self) -> None:
        self.vector_store = VectorStore().vector_store

    def retrieve(
        self,
        query: str,
        k: int = 30,
    ) -> list[Document]:
        """
        Retrieve the most relevant document chunks.
        """
        return self.vector_store.similarity_search(
            query=query,
            k=k,
        )