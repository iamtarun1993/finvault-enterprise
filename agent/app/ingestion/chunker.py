from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from app.models.rag_ingestion_state import RagIngestionState


class Chunker:
    def __init__(self, rag_ingestion_state: RagIngestionState, chunk_size=1000, chunk_overlap=250):
        self.rag_ingestion_state = rag_ingestion_state
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size = self.chunk_size, 
            chunk_overlap = self.chunk_overlap
        )


    def split_pdf(self):
        print("Splitting document: Started...")
        splitted_doc = self.splitter.split_documents(self.rag_ingestion_state.fetched_documents)
        self.rag_ingestion_state.splitted_documents = splitted_doc
        print("Splitting document: COMPLETED...")

