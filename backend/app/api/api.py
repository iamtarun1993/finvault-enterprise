from fastapi import APIRouter
from .auth import authRouter
from .role import roleRouter
from .organization import orgRouter

apiRouter = APIRouter()

routers = [
    authRouter,
    roleRouter,
    orgRouter
]

for router in routers:
    apiRouter.include_router(router)