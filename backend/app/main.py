from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, APIRouter
import uvicorn
import os
from app.db.session import ensure_database_exits, engine
from app.db.base import Base
import app.models # Automatically loads all models registered in app/models/__init__.py
from app.api import auth
from app.api import role
from app.api import organization



async def lifespan(app: FastAPI):
    ensure_database_exits()
    Base.metadata.create_all(bind=engine)  
    yield


backend_app = FastAPI(
    title="Backend API",
    lifespan=lifespan
    )

api_router = APIRouter(
    prefix="/api"
)

api_router.include_router(auth.router)
api_router.include_router(role.router)
api_router.include_router(organization.router)

@api_router.get("/health")
def health_check():
    return {
        "service": "backend",
        "status": "OK"
    }

backend_app.include_router(api_router)

def start_backend():
    port = int(os.getenv("BACKEND_PORT", 8001))
    uvicorn.run(
        app="app.main:backend_app",
        port=port,
        reload=True
    )

