from langchain_docling import DoclingLoader
from langchain_core.documents import Document
from app.models.rag_ingestion_state import RagIngestionState

class Parser:
    def __init__(self):
        pass

    def fetched_documents_in_rag_ingestion_state(self, rag_ingestion_state):
        rag_ingestion_state.fetched_documents = self._load_pdf(rag_ingestion_state.file_path)

    def _load_pdf(self, file_path):
        loader = DoclingLoader(file_path)
        pdf_documents = loader.load()
        return pdf_documents