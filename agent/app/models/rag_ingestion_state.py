from pydantic import BaseModel, Field
from langchain_core.documents import Document
from app.embeddings.provider import EmbeddingsClient
from app.models.rag_meta_data import RagMetaData
from app.ingestion.parse_pdf import Parser
from app.llm.synthesizer import Synthesizer
from app.ingestion.chunker import Chunker

class RagIngestionState(BaseModel):
    file_path: str = Field(description="Actual file path")
    fetched_documents: list[Document] = Field(description="Loaded documents", default=[])
    splitted_documents: list[Document] = Field(description="Splitted documents", default=[])
    vectors: list[list[float]] = Field(description="generated vectors", default=[])
    meta_data: RagMetaData = Field(description = "meta data for rag", default = None)

    def generate_fetched_documents(self):
        self.fetched_documents = Parser().load_pdf(file_path=self.file_path)

    def generate_meta_data(self):
        self.meta_data = RagMetaData(
            company="Apple",
            doc_type="10-Q",
            fiscal_year=2005,
            fiscal_quarter="Q2"
        )

    def generate_meta_data_temp(self):
        fetched_documents = self.fetched_documents[:5]

        context = ""
        for document in fetched_documents:
            context += document.page_content

        self.meta_data =  Synthesizer().generate_structure_output(query=context, structured_output=RagMetaData)

    def generate_splitted_doc(self):
        self.splitted_documents = Chunker(chunk_size=100, chunk_overlap=25).split_documents(self.fetched_documents)


    def generate_vectors(self):
        self.vectors = EmbeddingsClient().embed_documents(self.splitted_documents)