from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from app.models.embedding_generator import EmbeddingGenerator


class Chunker:
    def __init__(self, embedding_generator: EmbeddingGenerator, chunk_size=1000, chunk_overlap=250):
        self.embedding_generator = embedding_generator
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size = self.chunk_size, 
            chunk_overlap = self.chunk_overlap
        )


    def split_pdf(self):
        print("Splitting document: Started...")
        splitted_doc = self.splitter.split_documents(self.embedding_generator.fetched_documents)
        self.embedding_generator.splitted_documents = splitted_doc
        print("Splitting document: COMPLETED...")

