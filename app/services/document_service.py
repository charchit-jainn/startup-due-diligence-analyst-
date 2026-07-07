from pathlib import Path
import shutil

from fastapi import UploadFile

from app.rag.document_loader import DocumentLoader
from app.rag.text_splitter import TextSplitter
from app.rag.vector_store import VectorStore


class DocumentService:
    """
    Handles document ingestion into the RAG pipeline.
    """

    def __init__(self) -> None:
        self.upload_dir = Path("data/uploads")
        self.upload_dir.mkdir(parents=True, exist_ok=True)

        self.splitter = TextSplitter()
        self.vector_store = VectorStore()

    def process_document(
        self,
        file: UploadFile,
    ) -> dict:
        """
        Save, load, split and index a document.
        """

        file_path = self.upload_dir / file.filename

        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        documents = DocumentLoader.load(str(file_path))
        print("Documents loaded:", len(documents))

        chunks = self.splitter.split(documents)
        print("Chunks created:", len(chunks))

        self.vector_store.add_documents(chunks)

        self.vector_store.add_documents(chunks)

        return {
            "filename": file.filename,
            "documents_loaded": len(documents),
            "chunks_created": len(chunks),
            "status": "success",
        }