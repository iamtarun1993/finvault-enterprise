from langchain_cohere import CohereEmbeddings
from langchain_huggingface import HuggingFaceEmbeddings
import os
from langchain_core.documents import Document
from cohere.errors import TooManyRequestsError
import time
from langchain_voyageai import VoyageAIEmbeddings

class EmbeddingsClient:
    def __init__(self):
        app_env = os.getenv("APP_ENV")
        if app_env == "local":
            self.embedding_client = self._get_hugging_face_embeddings()
        elif app_env == "prod":
            self.embedding_client = self._get_cohere_embeddings()
        else:
            raise ValueError(
                f"Unsupported APP_ENV: '{app_env}'. Expected 'local' or 'prod'."
            )

    def _get_hugging_face_embeddings(self):
        return VoyageAIEmbeddings(model=os.getenv("VOYAGE_EMBED_MODEL"))

        # return HuggingFaceEmbeddings(
        #     model_name="BAAI/bge-small-en-v1.5",
        #     encode_kwargs={"normalize_embeddings": True},
        # )

        # return HuggingFaceEmbeddings(
        #     model_name="Qwen/Qwen3-Embedding-0.6B",
            
        #     model_kwargs={
        #         "model_kwargs": {"torch_dtype": "bfloat16"},
        #         "processor_kwargs": {"padding_side": "left"},
        #         "truncate_dim": int(os.getenv("VECTOR_DIMENSION")),  # Matches Cohere embed-v4.0 default dimension
        #     },
        #     query_encode_kwargs={"prompt_name": "query"},
        # )

        # return HuggingFaceEmbeddings(
        #     model_name="Alibaba-NLP/gte-Qwen2-1.5B-instruct",
        #     model_kwargs={
        #         "revision": "refs/pr/20",
        #         "model_kwargs": {"torch_dtype": "bfloat16"},
        #     },
        #     encode_kwargs={"normalize_embeddings": True},
        #     query_encode_kwargs={
        #         "prompt": "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery: ",
        #         "normalize_embeddings": True,
        #     },
        # )

        # return HuggingFaceEmbeddings(
        #     model_name="Qwen/Qwen3-Embedding-0.6B",
            
        #     model_kwargs={
        #         "model_kwargs": {"torch_dtype": "bfloat16"},
        #         "processor_kwargs": {"padding_side": "left"},
        #         "truncate_dim": int(os.getenv("VECTOR_DIMENSION")),  # Matches Cohere embed-v4.0 default dimension
        #     },
        #     query_encode_kwargs={"prompt_name": "query"},
        # )

    def _get_cohere_embeddings(self):
        return CohereEmbeddings(
            model=os.getenv("COHERE_EMBED_MODEL"), 
            cohere_api_key=os.getenv("COHERE_API_KEY")
        )

    def _internal_embed_documents(self, texts: list[str]):
        return self.embedding_client.embed_documents(texts)

    def embed_documents(self, documents: list[Document]):
        print("Embedding documents: Started...")
        texts = []
        for chunk in documents:
            texts.append(chunk.page_content)

        batch_size = 5 
        # Later make it 90
        vectors = []

        for i in range(0, len(texts), batch_size):
            batch_text = texts[i : i + batch_size]

            while True:
                try:
                    print(f"--------------processing embedding: {i}")
                    batch_vector = self._internal_embed_documents(batch_text)
                    vectors.extend(batch_vector)
                    break
                except TooManyRequestsError:
                    print("Rate limit hit. Waiting 60 seconds...")
                    time.sleep(60) # wait for 60 seconds

            break
            # Remove this later
            time.sleep(0.7) #Sleep ~0.7 seconds between calls to stay safely under 100 calls/min

        
        print("Embedding document: COMPLETED...")
        return vectors

    def embed_query(self, query: str):
        query_embeddings = self.embedding_client.embed_query(query)
        return query_embeddings