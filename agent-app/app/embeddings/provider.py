from langchain_cohere import CohereEmbeddings
import os
from langchain_core.documents import Document


class EmbeddingsClient:
    def __init__(self):
        self.cohere_client = CohereEmbeddings(
            model=os.getenv("COHERE_EMBED_MODEL"), 
            cohere_api_key=os.getenv("COHERE_API_KEY")
        )

    def embed_documents(self, documents: list[Document]):
        print("Embedding documents: Started...")
        texts = []
        for chunk in documents:
            texts.append(chunk.page_content)

        vectors = self.cohere_client.embed_documents(texts)
        print("Embedding document: COMPLETED...")
        return vectors

    def embed_query(self, query: str):
        query_embeddings = self.cohere_client.embed_query(query)
        return query_embeddings