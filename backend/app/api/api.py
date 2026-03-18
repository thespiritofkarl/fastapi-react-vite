from fastapi import APIRouter
from app.api.endpoints import user, site, study, files

api_router = APIRouter()
api_router.include_router(user.router, prefix="/users", tags=["users"])
api_router.include_router(site.router, prefix="/sites", tags=["sites"])
api_router.include_router(study.router, prefix="/studies", tags=["studies"])
api_router.include_router(files.router, prefix="/files", tags=["files"])
