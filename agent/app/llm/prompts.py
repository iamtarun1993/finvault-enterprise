
class Prompts:
    def __init__(self):
        pass

    def get_rag_retrieval_prompt(self, query, context):
        prompt = f"""Assume you are an AI agent who can answer user question based on context provided to you
            question: {query}

            context: {context}
        """
        return prompt