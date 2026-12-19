from app.embeddings import EmbeddingsClient
from app.vector_store import VectorStore
from app.llm import Prompts, Synthesizer
from app.ingestion import Parser, Chunker
from app.models.embedding_generator import EmbeddingGenerator
from app.models.rag_trace import RagTrace


def generate_embeddings(file_path: str):
    embedding_generator = EmbeddingGenerator(file_path=file_path)
    parser = Parser(
        embedding_generator=embedding_generator)
    parser.load_pdf()

    chunker = Chunker(
        embedding_generator=embedding_generator,
        chunk_size=100,
        chunk_overlap=25)
    chunker.split_pdf()

    embeddings_client = EmbeddingsClient()
    embeddings_client.generate_vectors_for_documents(
        embedding_generator=embedding_generator)

    vector_store = VectorStore()
    vector_store.store_vector_in_database(
        embedding_generator=embedding_generator)
    return "embedding generated successfully"

def answer_question(query: str, isStream: bool = False)->str:
    rag_trace = RagTrace(question=query)

    embeddings_client = EmbeddingsClient()
    embeddings_client.embed_query_for_rag_trace(rag_trace=rag_trace)

    vector_store = VectorStore()
    vector_store.context_for_rag_trace(rag_trace=rag_trace)

    prompt = Prompts()
    prompt.prompt_for_rag_trace(rag_trace=rag_trace)

    synthesizer = Synthesizer()

    if isStream:
        pass
        # for content in synthesizer.stream_response(generated_prompt):
        #     print(content, end="", flush=True)
    else:
        synthesizer.answer_for_rag_trace(rag_trace=rag_trace)
        return rag_trace.answer

