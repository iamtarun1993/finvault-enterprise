from app.embeddings import EmbeddingsClient
from app.vector_store import VectorStore
from app.llm import Prompts, Synthesizer
from ingestion import Parser, Chunker


def generate_embeddings():
    file_path = "../financial_data/FY26_Q4_Consolidated_Financial_Statements.pdf"
    parser = Parser(file_path)
    documents = parser.load_pdf()

    chunker = Chunker(documents=documents)
    splitted_documents = chunker.split_pdf()

    embeddings_client = EmbeddingsClient()
    embedding_vectors = embeddings_client.embed_documents(splitted_documents)

    vector_store = VectorStore()
    vector_store.upsert_vector(embedding_vectors, splitted_documents)
    return "embedding generated successfully"

def answer_question(query: str, isStream: bool = False)->str:
    embeddings_client = EmbeddingsClient()
    embedded_query = embeddings_client.embed_query(query)

    vectorStore = VectorStore()
    context = vectorStore.generate_context(embedded_query)

    prompt = Prompts()
    generated_prompt = prompt.get_rag_retrieval_prompt(query=query, context=context)

    synthesizer = Synthesizer()

    if isStream:
        pass
        # for content in synthesizer.stream_response(generated_prompt):
        #     print(content, end="", flush=True)
    else:
        return synthesizer.generate_response(prompt=generated_prompt)

