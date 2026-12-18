from fastapi import APIRouter
from app.core.main import answer_question

router = APIRouter()

@router.get("/query")
def answer_query(query):
    response = answer_question(query)
    return {"response": response}