from app.embeddings import EmbeddingsClient
from app.vector_store import VectorStore
from app.llm import Prompts, Synthesizer
from app.ingestion import Parser, Chunker
from app.models.rag_ingestion_state import RagIngestionState
from app.models.rag_trace import RagTrace
from app.models.rag_meta_data import RagMetaData


def file_validation(files: list[str]):
    invalid = []
    valid_files = []

    for file_name in files:
        try:
            with open(file_name, "r", encoding="utf-8") as file:
                valid_files.append(file_name)
        except Exception as error:
            invalid.append({
                "file": file_name,
                "reason": str(error)
            })

    return {
        "invalid": invalid,
        "valid_files": valid_files
    }

        
def generate_embeddings(file_path: str):
    print("generating embeddings for file", file_path)
    rag_ingestion_state = RagIngestionState(file_path=file_path)

    rag_ingestion_state.generate_fetched_documents()
    print("------------------- generate_fetched_documents")
    rag_ingestion_state.generate_meta_data()
    print("------------------- generate_meta_data")
    rag_ingestion_state.generate_splitted_doc()
    print("------------------- generate_splitted_doc")
    rag_ingestion_state.generate_vectors()
    print("------------------- generate_vectors")


    vector_store = VectorStore()
    vector_store.upsert_vector(
        vectors = rag_ingestion_state.vectors,
        documents = rag_ingestion_state.splitted_documents,
        meta_data= rag_ingestion_state.meta_data
    )
    return "embedding generated successfully"

def answer_question(query: str, isStream: bool = False)->str:
    rag_trace = RagTrace(question=query)

    rag_trace.generate_filter_meta_data()

    return rag_trace

    rag_trace.query_filter = rag_trace.filter_meta_data.generate_query_filter()
    rag_trace.generate_question_embedding()
    rag_trace.generate_retrieved_documents()
    rag_trace.generate_retrieved_context()
    rag_trace.generate_final_prompt()

    if isStream:
        pass
        # for content in synthesizer.stream_response(generated_prompt):
        #     print(content, end="", flush=True)
    else:
        rag_trace.generate_answer()
        # return {"answer": rag_trace.answer, "rag_trace": rag_trace, "internal_meta_data": internal_point}
        return rag_trace.answer

