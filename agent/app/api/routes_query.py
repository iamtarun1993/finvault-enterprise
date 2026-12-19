from fastapi import APIRouter
from app.core.main import answer_question
from pydantic import BaseModel

router = APIRouter()

class RagQueryInput(BaseModel):
    query: str

@router.post("/query")
def answer_query(input: RagQueryInput):
    response = answer_question(input.query)
    return {"response": response}