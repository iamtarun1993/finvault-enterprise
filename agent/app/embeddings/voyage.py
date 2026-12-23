from langchain_voyageai import VoyageAIEmbeddings
import os 

class VoyageProvider():
    def __init__(self):
        self.provider = VoyageAIEmbeddings(
            model= os.getenv("VOYAGE_EMBED_MODEL")
        )

    def embed_batch(self, texts: list[str]):
        batch_size = 5 
        vectors = []

        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]
            batch_vector = self.provider.embed_query(batch_text)
            vectors.extend(batch_vector)

    def embed_query(self, query):
        return self.provider.embed_query(query)