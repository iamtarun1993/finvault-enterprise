from langchain_docling import DoclingLoader
from langchain_core.documents import Document

class Parser:
    def __init__(self):
        pass


    def load_pdf(self, file_path):
        loader = DoclingLoader(file_path)
        pdf_documents = loader.load()
        return pdf_documents