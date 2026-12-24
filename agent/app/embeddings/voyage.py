from langchain_voyageai import VoyageAIEmbeddings
from voyageai.error import RateLimitError
import os 
import time

from app.embeddings.cache import EmbeddingsCache

class VoyageProvider():
    def __init__(self):
        self.provider = VoyageAIEmbeddings(
            model= os.getenv("VOYAGE_EMBED_MODEL")
        )

    def embed_batch(self, texts: list[str]):
        batch_size = 32
        vectors = []

        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]
            print(f"Processing embedding for {i} - {i + batch_size} out of {len(texts)}")
            embeddingsCache = EmbeddingsCache()
            is_skipping_vector_gen = False

            while True:
                try:
                    retrieved_vectors = embeddingsCache.get_data(batch_text)
                    if len(retrieved_vectors) == len(batch_text):
                        vectors.extend(retrieved_vectors)
                        print("skipping vector generation")
                        is_skipping_vector_gen = True
                    else:
                        print("generating vector generation")
                        batch_vector = self.provider.embed_documents(batch_text)
                        embeddingsCache.save_data(
                            texts = batch_text,
                            vectors = batch_vector
                        )
                        vectors.extend(batch_vector)
                        is_skipping_vector_gen = False
                        break
                except RateLimitError:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60)  # wait for 60 seconds

            if not is_skipping_vector_gen:
                time.sleep(21)

        print("Embedding document: COMPLETED...")
        return vectors

    def embed_query(self, query):
        return self.provider.embed_query(query)