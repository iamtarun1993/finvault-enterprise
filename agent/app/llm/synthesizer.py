
from typing import Type, cast, TypeVar

from app.models.rag_ingestion_state import RagIngestionState
from langchain_groq import ChatGroq
from app.models.rag_meta_data import RagMetaData
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel

# Define T before your class uses it
T = TypeVar("T", bound=BaseModel)

class Synthesizer:
    def __init__(self):
        self.llm = ChatGroq(
            model="openai/gpt-oss-120b",
        )

    def ingestion_meta_data(self, rag_ingestion_state: RagIngestionState):
        with_structured_output = self.llm.with_structured_output(RagMetaData,  method="json_schema")

        fetched_documents = rag_ingestion_state.fetched_documents[:5]

        context = ""
        for document in fetched_documents:
            context += document.page_content

        prompt = f"""Please generate desired output from the context 
            context: {context}
        """
        rag_meta_data = with_structured_output.invoke(prompt)
        rag_ingestion_state.meta_data = rag_meta_data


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

