from fastapi import FastAPI

from app.database import Base, engine
from app import models

from app.routers.document import router as document_router
from app.routers.selection import router as selection_router
from app.routers.generation import router as generation_router

# Create all database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CT200 QA System",
    version="1.0.0",
    description="AI Engineering Assignment - CT200 QA System"
)

# Include Routers
app.include_router(document_router)
app.include_router(selection_router)
app.include_router(generation_router)


@app.get("/")
def home():
    return {
        "message": "CT200 QA System Running 🚀",
        "docs": "/docs",
        "version": "1.0.0"
    }