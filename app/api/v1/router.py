from fastapi import APIRouter

from app.features.documents.v1.router import document_router

v1_router = APIRouter()


# PUBLIC ROUTES
v1_router.include_router(document_router, prefix="/documents", tags=["Documents"])
