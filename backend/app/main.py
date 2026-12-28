from fastapi import FastAPI, APIRouter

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

