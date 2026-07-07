from langchain_chroma import Chroma

from app.rag.embeddings import EmbeddingService


class VectorStore:
    """
    Wrapper around ChromaDB.
    """

    def __init__(self) -> None:
        self.vector_store = Chroma(
            collection_name="startup_documents",
            embedding_function=EmbeddingService().model,
            persist_directory="data/vector_db",
        )

    def add_documents(
        self,
        documents,
    ) -> None:
        self.vector_store.add_documents(documents)

    def as_retriever(self):
        return self.vector_store.as_retriever(
            search_kwargs={
                "k": 5,
            }
        )