from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.database import engine, Base
from app import models
from app.api.products import router as product_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=settings.APP_NAME,
    description="Intelligent Web Data Extraction and Analytics Platform",
    version="1.0.0",
    lifespan=lifespan
)

app.include_router(product_router)


@app.get("/")
def home():
    return {
        "application": "DataHarvest",
        "message": "Welcome to DataHarvest",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}