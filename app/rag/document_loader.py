from pathlib import Path

from langchain_core.documents import Document
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader,
)


class DocumentLoader:
    """
    Loads supported documents into LangChain Document objects.
    """

    @staticmethod
    def load(file_path: str) -> list[Document]:
        """
        Load a document based on its file extension.

        Args:
            file_path: Path to the uploaded file.

        Returns:
            List of LangChain Document objects.

        Raises:
            ValueError: If the file type is unsupported.
        """

        extension = Path(file_path).suffix.lower()

        if extension == ".pdf":
            loader = PyPDFLoader(file_path)

        elif extension == ".docx":
            loader = Docx2txtLoader(file_path)

        elif extension == ".txt":
            loader = TextLoader(file_path, encoding="utf-8")

        else:
            raise ValueError(
                f"Unsupported file type: {extension}"
            )

        return loader.load()