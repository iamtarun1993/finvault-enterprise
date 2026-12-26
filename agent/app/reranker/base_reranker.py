import voyageai
from langchain_core.documents import Document


class ReRanker():
    def __init__(self):
        self.voyageai_client = voyageai.Client()

    def rerank_documents(self, documents: list[Document], query, top_k):
        re_ranked_docs = self.voyageai_client.rerank(
            documents = documents,
            query =  query,
            model = "rerank-3",
            top_k = top_k
        )

        return re_ranked_docs.results
