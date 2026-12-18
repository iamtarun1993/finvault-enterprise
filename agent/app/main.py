from fastapi import FastAPI
from app.api import routes_query, routes_embeddings
from dotenv import load_dotenv
load_dotenv()

app = FastAPI(title="Agent API")

app.include_router(routes_query.router)
app.include_router(routes_embeddings.router)

@app.get("/health")
def health_check():
    return {"status": "OK"}