from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routers import health, auth, agents, social, dashboard, ws, admin

from app.core.config import settings


def create_app() -> FastAPI:
    app = FastAPI(title="AI Digital Assistant Backend")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health.router)
    app.include_router(auth.router, prefix="/auth", tags=["auth"])
    app.include_router(agents.router, prefix="/agents", tags=["agents"])
    app.include_router(social.router, prefix="/social", tags=["social"])
    app.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
    app.include_router(admin.router)
    app.include_router(ws.router)

    return app


app = create_app()
