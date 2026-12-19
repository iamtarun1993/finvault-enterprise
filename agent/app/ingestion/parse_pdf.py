from langchain_docling import DoclingLoader
from langchain_core.documents import Document
from app.models.embedding_generator import EmbeddingGenerator

class Parser:
    def __init__(self, embedding_generator: EmbeddingGenerator):
        self.embedding_generator = embedding_generator

    def load_pdf(self):
        print("Loading document: STARTED...")
        loader = DoclingLoader(self.embedding_generator.file_path)
        pdf_documents = loader.load()
        self.embedding_generator.fetched_documents = pdf_documents
        print("Loading document: COMPLETED...")
