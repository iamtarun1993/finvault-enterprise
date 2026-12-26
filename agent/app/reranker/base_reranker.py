from langchain_core.documents import Document
from app.providers.voyageai import VoyageAIProvider
from app.core.config import config


class ReRanker():
    def __init__(self):
        embedding_provider = config.EMBEDDING_PROVIDER
        if embedding_provider == "voyage":
            self.provider = VoyageAIProvider()

    def rerank_documents(self, documents: list[Document], query, top_k):
        return self.provider.rerank_documents(
            documents = documents,
            query = query,
            top_k = top_k
        )
