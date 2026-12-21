from fastapi import APIRouter, BackgroundTasks
from app.core.main import file_validation, generate_embeddings
from pydantic import BaseModel

router = APIRouter(
    prefix="/embeddings"
)

class EmbeddingsInput(BaseModel):
    files: list[str]


@router.post("/upload")
def create_embedding(input: EmbeddingsInput, background_task: BackgroundTasks):
    files = input.files

    file_validator = file_validation(files)
    valid_files = file_validator["valid_files"]

    response = {
        "messages": f"Embeddings getting generated for {len(valid_files)} files",
        **file_validator
    }

    for file in valid_files:
        background_task.add_task(generate_embeddings, file_path=file)

    return {"response": response}

@router.post("/all")
def sync_embeddings():
    pass