from langchain_cohere import CohereEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
import os
from langchain_core.documents import Document
from cohere.errors import TooManyRequestsError
import time
from langchain_voyageai import VoyageAIEmbeddings

class EmbeddingsClient:
    def __init__(self):
        app_env = os.getenv("APP_ENV")
        if app_env == "local":
            self.embedding_client = self._get_voyage_embeddings_client()
        elif app_env == "prod":
            self.embedding_client = self._get_cohere_embeddings_client()
        else:
            raise ValueError(
                f"Unsupported APP_ENV: '{app_env}'. Expected 'local' or 'prod'."
            )

    def _get_voyage_embeddings_client(self):
        return VoyageAIEmbeddings(
            model=os.getenv("VOYAGE_EMBED_MODEL")
        )

    def _get_cohere_embeddings_client(self):
        return CohereEmbeddings(
            model=os.getenv("COHERE_EMBED_MODEL"), 
            cohere_api_key=os.getenv("COHERE_API_KEY")
        )

    def _internal_embed_documents(self, texts: list[str]):
        return self.embedding_client.embed_documents(texts)

    def embed_documents(self, documents: list[Document]):
        texts = []
        for chunk in documents:
            texts.append(chunk.page_content)

        app_env = os.getenv("APP_ENV")
        if app_env == "local":
            self._embed_documents_for_voyage()
        elif app_env == "prod":
            self._embed_documents_for_cohere()

    def _embed_documents_for_voyage(self, texts: list[str]):
        batch_size = 5 
        vectors = []

        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]

            while True:
                try:
                    batch_vector = self._internal_embed_documents(batch_text)
                    vectors.extend(batch_vector)
                    break
                except TooManyRequestsError:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60) # wait for 60 seconds

            time.sleep(0.7) #Sleep ~0.7 seconds between calls to stay safely under 100 calls/min

        print("Embedding document: COMPLETED...")
        return vectors

    def _embed_documents_for_cohere(self, texts: list[Document]):
        batch_size = 90
        vectors = []

        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]

            while True:
                try:
                    batch_vector = self._internal_embed_documents(batch_text)
                    vectors.extend(batch_vector)
                    break
                except TooManyRequestsError:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60) # wait for 60 seconds

            time.sleep(0.7) #Sleep ~0.7 seconds between calls to stay safely under 100 calls/min
        
        print("Embedding document: COMPLETED...")
        return vectors

    def embed_query(self, query: str):
        query_embeddings = self.embedding_client.embed_query(query)
        return query_embeddings