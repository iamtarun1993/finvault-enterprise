from langchain_cohere import CohereEmbeddings
import os
from langchain_core.documents import Document
from app.models.rag_ingestion_state import RagIngestionState
from app.models.rag_trace import RagTrace
from cohere.errors import TooManyRequestsError
import time


class EmbeddingsClient:
    def __init__(self):
        self.cohere_client = CohereEmbeddings(
            model=os.getenv("COHERE_EMBED_MODEL"), 
            cohere_api_key=os.getenv("COHERE_API_KEY")
        )

    def _embed_documents(self, documents: list[Document]):
        print("Embedding documents: Started...")
        texts = []
        for chunk in documents:
            texts.append(chunk.page_content)

        batch_size = 90
        vectors = []

        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]

            while True:
                try:
                    batch_vector = self.cohere_client.embed_documents(batch_text)
                    vectors.extend(batch_vector)
                    break
                except TooManyRequestsError:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60) # wait for 60 seconds

            time.sleep(0.7) #Sleep ~0.7 seconds between calls to stay safely under 100 calls/min

        
        print("Embedding document: COMPLETED...")
        return vectors

    def generate_vectors_for_documents(self, rag_ingestion_state: RagIngestionState):
        rag_ingestion_state.vectors = self._embed_documents(rag_ingestion_state.splitted_documents)


    def embed_query(self, query: str):
        query_embeddings = self.cohere_client.embed_query(query)
        return query_embeddings

    def embed_query_for_rag_trace(self, rag_trace: RagTrace):
        rag_trace.question_embedding = self.embed_query(rag_trace.question)