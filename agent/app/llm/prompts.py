from app.models.rag_trace import RagTrace

class Prompts:
    def __init__(self):
        pass

    def _get_rag_retrieval_prompt(self, query, context):
        prompt = f"""Assume you are an AI agent who can answer user question based on context provided to you
            question: {query}

            context: {context}
        """
        return prompt

    def prompt_for_rag_trace(self, rag_trace: RagTrace):
        rag_trace.generated_prompt = self._get_rag_retrieval_prompt(
            query=rag_trace.question,
            context=rag_trace.retrieved_context
        )