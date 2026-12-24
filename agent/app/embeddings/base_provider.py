
from app.embeddings.cache import EmbeddingsCache
import time

class BaseProvider():
    def __init__(self, provider, batch_size: int, rate_limit_error: Exception, sleep_time: float):
        self.provider = provider
        self.batch_size = batch_size
        self.embeddingsCache = EmbeddingsCache()
        self.rate_limit_error = rate_limit_error
        self.sleep_time = sleep_time

    def embed_batch(self, texts: list[str]):
        vectors = []
        batch_size = self.batch_size

        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]
            print(f"Processing embedding for {i} - {i + batch_size} out of {len(texts)}")
            is_skipping_vector_gen = False

            while True:
                try:
                    retrieved_vectors = self.embeddingsCache.get_data(batch_text)
                    if len(retrieved_vectors) == len(batch_text):
                        vectors.extend(retrieved_vectors)
                        print("fetching vector from cache DB")                        
                        is_skipping_vector_gen = True
                        break
                    else:
                        print("generating vector by embed model")
                        batch_vector = self.provider.embed_documents(batch_text)
                        self.embeddingsCache.save_data(
                            texts = batch_text,
                            vectors = batch_vector
                        )
                        vectors.extend(batch_vector)
                        is_skipping_vector_gen = False
                        break
                except self.rate_limit_error:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60)  # wait for 60 seconds

            if not is_skipping_vector_gen:
                time.sleep(self.sleep_time)

        print("Embedding document: COMPLETED...")
        return vectors