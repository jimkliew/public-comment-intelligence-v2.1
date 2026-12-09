"""FastAPI application — REST API for Public Comment Intelligence dashboard."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import router
from config import get_settings
from graph import close_driver, init_schema


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    init_schema()
    yield
    # Shutdown
    close_driver()


app = FastAPI(
    title="Public Comment Intelligence API",
    description="AI-Enabled Public Comment Intelligence & Substantiveness Analysis",
    version="2.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[o.strip() for o in get_settings().cors_origins.split(",") if o.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")


@app.get("/health")
def health():
    return {"status": "ok", "version": "2.0.0"}
