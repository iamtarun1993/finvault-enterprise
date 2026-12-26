import os

class DevelopmentConfig():
    EMBEDDING_PROVIDER = "voyage"
    EMBEDDING_MODEL = "voyage-4"
    VECTOR_DIMENSION = 1024
    SPARSE_VECTOR_ALGO = "Qdrant/bm25"

class ProductionConfig():
    EMBEDDING_PROVIDER = "cohere"
    EMBEDDING_MODEL = "embed-v4.0"
    VECTOR_DIMENSION = 1536
    SPARSE_VECTOR_ALGO = "Qdrant/bm25"



def get_config():
    env = os.getenv("APP_ENV")

    if (env == "prod"):
        return ProductionConfig()
    return DevelopmentConfig()

config = get_config()