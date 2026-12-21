import os
from qdrant_client import QdrantClient, models
from qdrant_client.models import VectorParams, Distance, PointStruct
from app.models.rag_ingestion_state import RagIngestionState
import uuid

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
                **dumped_metadata,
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

    def query_points(self, embedded_query, query_filter=None):
        results = self.qdrant_client.query_points(
            collection_name=self.COLLECTION_NAME,
            query = embedded_query,
            limit = 5,
            query_filter = query_filter,
            with_payload = True
        )

        return results


        

   