from langchain_docling import DoclingLoader
from langchain_core.documents import Document
from app.models.rag_ingestion_state import RagIngestionState

class Parser:
    def __init__(self, rag_ingestion_state: RagIngestionState):
        self.rag_ingestion_state = rag_ingestion_state

    def load_pdf(self):
        print("Loading document: STARTED...")
        loader = DoclingLoader(self.rag_ingestion_state.file_path)
        pdf_documents = loader.load()
        self.rag_ingestion_state.fetched_documents = pdf_documents
        print("Loading document: COMPLETED...")
