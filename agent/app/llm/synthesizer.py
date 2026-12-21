
from typing import Type, cast, TypeVar
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel

# Define T before your class uses it
T = TypeVar("T", bound=BaseModel)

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

    def generate_structure_output(self, query: str, structured_output: Type[T]) -> T:
        llm_with_structured_output = self.llm.with_structured_output(structured_output)

        prompt = ChatPromptTemplate.from_messages(
            [
                ("system", "You are a data extractor from a string, extract the desired output from the query"),
                ("human", "Query: {query}")
            ]
        )

        chain = prompt | llm_with_structured_output
        res = chain.invoke({"query": query})
        return res

