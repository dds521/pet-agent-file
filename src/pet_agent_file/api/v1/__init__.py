"""API v1 路由"""
from fastapi import APIRouter
from .health import router as health_router
from .celery_demo import router as celery_demo_router

router = APIRouter()
router.include_router(health_router, prefix="/health", tags=["health"])
router.include_router(celery_demo_router, prefix="/celery", tags=["celery-demo"])
