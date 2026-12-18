from fastapi import APIRouter
from app.core.main import generate_embeddings

router = APIRouter()

@router.post("/embeddings")
def create_embedding():
    res = generate_embeddings()
    return {"status": res}
