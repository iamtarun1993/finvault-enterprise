from langchain_voyageai import VoyageAIEmbeddings
from voyageai.error import RateLimitError
import os 
from app.embeddings.base_provider import BaseProvider
from app.core.config import config

class VoyageProvider(BaseProvider):
    def __init__(self):
        self.provider = VoyageAIEmbeddings(
            model=config.EMBEDDING_MODEL
        )

        super().__init__(
            provider = self.provider,
            batch_size = 32,
            sleep_time = 21,
            rate_limit_error = RateLimitError
        )

    def embed_query(self, query):
        return self.provider.embed_query(query)

    def embed_documents(self, texts: list[str]):
        return self.provider.embed_documents(texts=texts)