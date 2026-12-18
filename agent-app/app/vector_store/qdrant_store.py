import os
from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance, PointStruct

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

    def upsert_vector(self, vectors, documents):
        print("Upsert vector: Started...")
        points = []
        for index, vector in enumerate(vectors):
            payload = {
                **documents[index].metadata, 
                "original_text": documents[index].page_content
            }

            point = PointStruct(
                id = index,
                vector = vector,
                payload = payload
            )
            points.append(point)

        self.qdrant_client.upsert(collection_name=self.COLLECTION_NAME, points=points)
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
