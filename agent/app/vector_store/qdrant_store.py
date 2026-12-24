import os
from qdrant_client import QdrantClient, models
from qdrant_client.models import VectorParams, Distance, PointStruct
from app.core.config import config
import uuid

class VectorStore:
    def __init__(self):
        self.qdrant_client = QdrantClient(url=os.getenv("QDRANT_DB_URL"))
        self.DIMENSION = config.VECTOR_DIMENSION
        self.COLLECTION_NAME = os.getenv("QDRANT_DB_COLLECTION_NAME")
        self._ensure_collections()
        self.__create_collection_index()

    def _ensure_collections(self) -> None:
        if not self.qdrant_client.collection_exists(self.COLLECTION_NAME):
            print("Creating Collection...")
            self.qdrant_client.create_collection(
                collection_name=self.COLLECTION_NAME,
                vectors_config=VectorParams(size=self.DIMENSION, distance=Distance.COSINE)
            )

    def __create_collection_index(self):
        self.qdrant_client.create_payload_index(
            collection_name=self.COLLECTION_NAME,
            field_name="company",
            field_schema=models.TextIndexParams(
                type="text",
                tokenizer=models.TokenizerType.WORD,
                lowercase=True,  # Makes queries case-insensitive
            ),
        )

    def upsert_vector(self, vectors, documents, meta_data):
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


        

   