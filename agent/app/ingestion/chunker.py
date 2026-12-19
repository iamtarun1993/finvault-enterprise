from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from app.models.rag_ingestion_state import RagIngestionState


class Chunker:
    def __init__(self, chunk_size=1000, chunk_overlap=250):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size = self.chunk_size, 
            chunk_overlap = self.chunk_overlap
        )

    def split_doc_in_rag_ingestion_state(self, rag_ingestion_state: RagIngestionState):
        rag_ingestion_state.splitted_documents = self._split_documents(rag_ingestion_state.fetched_documents)

    def _split_documents(self, documents):
        splitted_doc = self.splitter.split_documents(documents)
        return splitted_doc

