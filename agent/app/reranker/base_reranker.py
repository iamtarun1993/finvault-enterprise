from langchain_core.documents import Document
from app.providers.cohereai import CohereAIProvider
from app.providers.voyageai import VoyageAIProvider
from app.core.config import config


class ReRanker():
    def __init__(self):
        embedding_provider = config.EMBEDDING_PROVIDER
        if embedding_provider == "voyage":
            self.provider = VoyageAIProvider()
        if embedding_provider == "cohere":
            self.provider = CohereAIProvider()

    def rerank_documents(self, documents: list[str], query: str, top_k: int):
        return self.provider.rerank_documents(
            documents = documents,
            query = query,
            top_k = top_k
        )
