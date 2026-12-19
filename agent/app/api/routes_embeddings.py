from fastapi import APIRouter
from app.core.main import generate_embeddings
from pydantic import BaseModel

router = APIRouter()


class EmbeddingsInput(BaseModel):
    file_path: str


@router.post("/embeddings")
def create_embedding(input: EmbeddingsInput):
    res = generate_embeddings(input.file_path)
    return {"response": res}
