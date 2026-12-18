from langchain_docling import DoclingLoader
from langchain_core.documents import Document

class Parser:
    def __init__(self, file_path: str):
        self.file_path = file_path

    def load_pdf(self) -> list[Document]:
        print("Loading document: STARTED...")
        loader = DoclingLoader(self.file_path)
        pdf_documents = loader.load()
        print("Loading document: COMPLETED...")

        return pdf_documents