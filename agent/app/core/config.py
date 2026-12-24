import os

class DevelopmentConfig():
    EMBEDDING_PROVIDER = "voyage"
    EMBEDDING_MODEL = os.getenv("VOYAGE_EMBED_MODEL")

class ProductionConfig():
    EMBEDDING_PROVIDER = "cohere"
    EMBEDDING_MODEL = os.getenv("COHERE_EMBED_MODEL")


def get_config():
    env = os.getenv("APP_ENV")

    if (env == "prod"):
        return ProductionConfig()
    return DevelopmentConfig()

config = get_config()