
from langchain_groq import ChatGroq
from app.models.rag_trace import RagTrace

class Synthesizer:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
        )

    def answer_for_rag_trace(self, rag_trace: RagTrace):
        rag_trace.answer = self._generate_response(rag_trace.generated_prompt)

    def _generate_response(self, prompt):
        return self.llm.invoke(prompt).content

    def stream_response(self, prompt):
        for chunk in self.llm.stream(prompt):
            yield chunk.content
