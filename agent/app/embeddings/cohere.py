from langchain_cohere import CohereEmbeddings
from cohere.errors import TooManyRequestsError
import time
import os

class CohereProvider():
    def __init__(self):
        self.provider = CohereEmbeddings(
            model=os.getenv("COHERE_EMBED_MODEL"), 
            cohere_api_key=os.getenv("COHERE_API_KEY")
        )

    def embed_batch(self, texts: list[str]):
        batch_size = 90
        vectors = []
    
        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]
            print(f"Processing embedding for {i} - {i + batch_size} out of {len(texts)}")

            while True:
                try:
                    batch_vector = self.provider.embed_documents(batch_text)
                    vectors.extend(batch_vector)
                    break
                except TooManyRequestsError:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60) # wait for 60 seconds

            time.sleep(0.7) #Sleep ~0.7 seconds between calls to stay safely under 100 calls/min
        
        print("Embedding document: COMPLETED...")
        return vectors

    def embed_query(self, query: str):
        return self.provider.embed_query(query)

