from langchain_huggingface import HuggingFaceEmbeddings


class EmbeddingService:
    """
    Creates embeddings using a local Sentence Transformer model.
    """

    def __init__(self) -> None:
        self._embeddings = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5",
            encode_kwargs={
                "normalize_embeddings": True,
            },
        )

    @property
    def model(self) -> HuggingFaceEmbeddings:
        """
        Returns the embedding model.
        """
        return self._embeddings