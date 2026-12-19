
from langchain_groq import ChatGroq

class Synthesizer:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
        )

    def generate_response(self, prompt):
        return self.llm.invoke(prompt).content

    def stream_response(self, prompt):
        for chunk in self.llm.stream(prompt):
            yield chunk.content
