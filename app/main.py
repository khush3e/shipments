from fastapi import FastAPI

from app.api.routes import health

app = FastAPI(title="Shipmenets API")

app.include_router(health.router, prefix="/api", tags=["health"])
