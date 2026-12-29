from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI, APIRouter
import uvicorn
import os
from app.db.session import ensure_database_exits

backend_app = FastAPI(title="Backend API")

api_router = APIRouter(
    prefix="/api"
)

@api_router.get("/health")
def health_check():
    return {
        "service": "backend",
        "status": "OK"
    }

backend_app.include_router(api_router)

def start_backend():
    ensure_database_exits()
    port = int(os.getenv("PORT", 8001))
    uvicorn.run(
        app="app.main:backend_app",
        port=port,
        reload=True
    )

