from app.embeddings import EmbeddingsClient
from app.vector_store import VectorStore
from app.llm import Prompts, Synthesizer
from app.ingestion import Parser, Chunker
from app.models.rag_ingestion_state import RagIngestionState
from app.models.rag_trace import RagTrace


def generate_embeddings(file_path: str):
    rag_ingestion_state = RagIngestionState(file_path=file_path)
    parser = Parser()
    parser.fetched_documents_in_rag_ingestion_state(rag_ingestion_state=rag_ingestion_state)

    synthesizer = Synthesizer()
    synthesizer.ingestion_meta_data(rag_ingestion_state=rag_ingestion_state)

    chunker = Chunker(
        chunk_size=1000,
        chunk_overlap=250)
    chunker.split_doc_in_rag_ingestion_state(rag_ingestion_state=rag_ingestion_state)

    embeddings_client = EmbeddingsClient()
    embeddings_client.generate_vectors_for_documents(
        rag_ingestion_state=rag_ingestion_state)

    vector_store = VectorStore()
    vector_store.store_vector_in_database(
        rag_ingestion_state=rag_ingestion_state)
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

