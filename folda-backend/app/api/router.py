from fastapi import APIRouter

from app.api.routes import health, impact, knode, resource_iq, vecta

api_router = APIRouter(prefix="/api")
api_router.include_router(health.router)
api_router.include_router(resource_iq.router)
api_router.include_router(knode.router)
api_router.include_router(vecta.router)
api_router.include_router(impact.router)
