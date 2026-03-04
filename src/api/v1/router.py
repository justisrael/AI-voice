"""API v1 router."""

from fastapi import APIRouter

from .health import router as health_router
from .speech import router as speech_router

# Main v1 router
router = APIRouter(prefix="/v1")

# Include sub-routers
router.include_router(health_router, tags=["Health"])
router.include_router(speech_router, prefix="/speech", tags=["Speech"])
