import cohere
import os
from langchain_core.documents import Document


class CohereAIProvider():
    def __init__(self):
        self.provide = cohere.ClientV2(
            api_key = os.getenv("COHERE_API_KEY")
        )

    def rerank_documents(self, documents: list[str], query: str, top_k: int):
        re_ranked_docs = self.provide.rerank(
            model="rerank-v3.5",
            query=query,
            documents=documents,
            top_n=top_k
        )

        return re_ranked_docs.results
