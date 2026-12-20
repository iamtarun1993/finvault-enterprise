from pydantic import BaseModel, Field
from langchain_core.documents import Document
from app.models.rag_meta_data import RagMetaData

class RagIngestionState(BaseModel):
    file_path: str = Field(description="Actual file path")
    fetched_documents: list[Document] = Field(description="Loaded documents", default=[])
    splitted_documents: list[Document] = Field(description="Splitted documents", default=[])
    vectors: list[list[float]] = Field(description="generated vectors", default=[])
    meta_data: RagMetaData = Field(description = "meta data for rag", default = None)