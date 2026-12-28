from fastapi import FastAPI, APIRouter
import uvicorn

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

def start_app():
    port = 8123
    uvicorn.run("app.main:backend_app", port=port, reload=True)

