import os
from qdrant_client import QdrantClient, models
from app.core.config import config
import uuid

class VectorStore:
    def __init__(self):
        self.qdrant_client = QdrantClient(url=os.getenv("QDRANT_DB_URL"))
        self.DIMENSION = config.VECTOR_DIMENSION
        self.COLLECTION_NAME = os.getenv("QDRANT_DB_COLLECTION_NAME")
        self.DENSE_VECTOR_NAME = "dense"
        self.SPARSE_VECTOR_NAME = "sparse"
        self._ensure_collections()
        self.__create_collection_index()

    def _ensure_collections(self) -> None:
        if not self.qdrant_client.collection_exists(self.COLLECTION_NAME):
            print("Creating Collection...")
            self.qdrant_client.create_collection(
                collection_name=self.COLLECTION_NAME,
                vectors_config={
                    self.DENSE_VECTOR_NAME: models.VectorParams(
                        size=self.DIMENSION, 
                        distance=models.Distance.COSINE
                    )},
                sparse_vectors_config={
                    self.SPARSE_VECTOR_NAME: 
                    models.SparseVectorParams(modifier=models.Modifier.IDF)
                    }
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

            point = models.PointStruct(
                id = uuid.uuid4(),
                vector = {
                    self.DENSE_VECTOR_NAME: vector,
                    self.SPARSE_VECTOR_NAME: models.Document(
                        text = documents[index].page_content, 
                        model = config.SPARSE_VECTOR_ALGO
                    )
                },
                payload = payload
            )
            points.append(point)

        self.qdrant_client.upload_points(
            collection_name=self.COLLECTION_NAME,
            points=points,
            batch_size=100
        )
        print("Upsert vector: Completed...")

    def query_dense_points(self, embedded_query, query_filter=None):
        results = self.qdrant_client.query_points(
            collection_name=self.COLLECTION_NAME,
            using=self.DENSE_VECTOR_NAME,
            query = embedded_query,
            limit = 5,
            query_filter = query_filter,
            with_payload = True
        )

        return results

    def hybrid_search_points(self, query: str, embedded_query: list[float], query_filter = None):
        results = self.qdrant_client.query_points(
            collection_name=self.COLLECTION_NAME,
            prefetch=[
                models.Prefetch(
                    query = embedded_query,
                    using = self.DENSE_VECTOR_NAME,
                    filter = query_filter,
                    limit = 20
                ),
                models.Prefetch(
                    query = models.Document(
                        text = query,
                        model = config.SPARSE_VECTOR_ALGO
                    ),
                    filter = query_filter,
                    using = self.SPARSE_VECTOR_NAME,
                    limit = 20,
                )
            ],
            query = models.FusionQuery(fusion=models.Fusion.RRF),
            limit = 10,
            with_payload = True
        )

        return results.points
