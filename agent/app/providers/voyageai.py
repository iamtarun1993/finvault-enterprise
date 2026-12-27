import voyageai
from langchain_core.documents import Document

class VoyageAIProvider():
    def __init__(self):
        self.provider = voyageai.Client()

    def rerank_documents(self, documents: list[str], query: str, top_k: int):
        re_ranked_docs = self.provider.rerank(
            documents = documents,
            query =  query,
            model = "rerank-3",
            top_k = top_k
        )

        return re_ranked_docs.results