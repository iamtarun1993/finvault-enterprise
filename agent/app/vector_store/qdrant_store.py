import os
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct
from app.models.rag_ingestion_state import RagIngestionState
from app.models.rag_trace import RagTrace
import uuid

class Settings:
    def __init__(self):
        pass

class VectorStore:
    def __init__(self):
        self.qdrant_client = QdrantClient(url=os.getenv("QDRANT_DB_URL"))
        self.DIMENSION = 1536
        self.COLLECTION_NAME = os.getenv("QDRANT_DB_COLLECTION_NAME")
        self._ensure_collections()


    def _ensure_collections(self) -> None:
        if not self.qdrant_client.collection_exists(self.COLLECTION_NAME):
            print("Creating Collection...")
            self.qdrant_client.create_collection(
                collection_name=self.COLLECTION_NAME,
                vectors_config=VectorParams(size=self.DIMENSION, distance=Distance.COSINE)
            )

    def store_vector_in_database(self, rag_ingestion_state: RagIngestionState):
        vectors = rag_ingestion_state.vectors
        documents = rag_ingestion_state.splitted_documents
        meta_data = rag_ingestion_state.meta_data
        self._upsert_vector(vectors, documents, meta_data)


    def _upsert_vector(self, vectors, documents, meta_data):
        dumped_metadata = meta_data.model_dump()
        points = []
        for index, vector in enumerate(vectors):
            payload = {
                **documents[index].metadata,
                "internal_meta_data": dumped_metadata,
                "original_text": documents[index].page_content
            }

            point = PointStruct(
                id = uuid.uuid4(),
                vector = vector,
                payload = payload
            )
            points.append(point)

        # self.qdrant_client.upsert(collection_name=self.COLLECTION_NAME, points=points)
        self.qdrant_client.upload_points(
            collection_name=self.COLLECTION_NAME,
            points=points,
            batch_size=100
        )
        print("Upsert vector: Completed...")

    def _query_points(self, embedded_query):
        results = self.qdrant_client.query_points(
            collection_name=self.COLLECTION_NAME,
            query = embedded_query,
            limit = 5,
            with_payload = True
        )

        return results

    def generate_context(self, embedded_query):
        results = self._query_points(embedded_query)
        context = ""
        for point in results.points:
            chunk = point.payload["original_text"]
            context += chunk + "\n"

        return context

    def _generate_context_from_documents(self, documents):
        context = ""
        for point in documents.points:
            chunk = point.payload["original_text"]
            context += chunk + "\n"
        return context

    def context_for_rag_trace(self, rag_trace: RagTrace):
        rag_trace.retrieved_documents = self._query_points(rag_trace.question_embedding)
        rag_trace.retrieved_context = self._generate_context_from_documents(rag_trace.retrieved_documents)
