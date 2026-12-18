from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document


class Chunker:
    def __init__(self, documents: list[Document], chunk_size=1000, chunk_overlap=250):
        self.documents = documents
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size = self.chunk_size, 
            chunk_overlap = self.chunk_overlap
        )


    def split_pdf(self):
        print("Splitting document: Started...")
        splitted_doc = self.splitter.split_documents(self.documents)
        print("Splitting document: COMPLETED...")

        return splitted_doc

