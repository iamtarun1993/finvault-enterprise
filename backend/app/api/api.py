from fastapi import APIRouter
from .auth import authRouter
from .role import roleRouter
from .org import orgRouter
from .org_users import orgUsersRouter

apiRouter = APIRouter()

routers = [
    authRouter,
    roleRouter,
    orgRouter,
    orgUsersRouter
]

for router in routers:
    apiRouter.include_router(router)