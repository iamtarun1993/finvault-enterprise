from langchain_voyageai import VoyageAIEmbeddings
from voyageai.error import RateLimitError
import os 
import time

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

            while True:
                try:
                    batch_vector = self.provider.embed_documents(batch_text)
                    vectors.extend(batch_vector)
                    break
                except RateLimitError:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60)  # wait for 60 seconds

            time.sleep(21)

        print("Embedding document: COMPLETED...")
        return vectors

    def embed_query(self, query):
        return self.provider.embed_query(query)