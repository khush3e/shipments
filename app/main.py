from fastapi import FastAPI
from app.db.session import engine
from app.db.base import Base
from app.api.routes import health

# Create tables in Postgres
# (Once you create models, import them here before calling create_all)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="shipments API")

# Register routers here as you build them
app.include_router(health.router, prefix="/api", tags=["health"])
