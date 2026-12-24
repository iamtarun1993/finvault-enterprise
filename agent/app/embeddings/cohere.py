from langchain_cohere import CohereEmbeddings
from cohere.errors import TooManyRequestsError
import os

from app.embeddings.base_provider import BaseProvider
from app.core.config import config


class CohereProvider(BaseProvider):
    def __init__(self):
        self.provider = CohereEmbeddings(
            model = config.EMBEDDING_MODEL, 
            cohere_api_key=os.getenv("COHERE_API_KEY")
        )

        super().__init__(
            provider = self.provider,
            batch_size = 90,
            rate_limit_error = TooManyRequestsError,
            sleep_time = 0.7
        )

    def embed_query(self, query: str):
        return self.provider.embed_query(query)

    def embed_documents(self, texts: list[str]):
        return self.provider.embed_documents(texts=texts)

