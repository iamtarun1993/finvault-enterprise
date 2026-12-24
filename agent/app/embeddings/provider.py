import os
from langchain_core.documents import Document
from app.embeddings.cache import EmbeddingsCache
from app.embeddings.voyage import VoyageProvider
from app.embeddings.cohere import CohereProvider
from app.core.config import config

class EmbeddingsClient:
    def __init__(self):
        embedding_provider = config.EMBEDDING_PROVIDER
        if embedding_provider == "voyage":
            self.provider = VoyageProvider()
        elif embedding_provider == "cohere":
            self.provider = CohereProvider()
        else:
            raise ValueError(
                f"Unsupported APP_ENV: '{embedding_provider}'. Expected 'voyage' or 'cohere'."
            )


    def embed_documents(self, documents: list[Document]):
        texts = []
        for chunk in documents:
            texts.append(chunk.page_content)

        return self.provider.embed_batch(texts=texts)


    def embed_query(self, query: str):
        return self.provider.embed_query(query=query)

