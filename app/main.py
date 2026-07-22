from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="AI Chat API",
    description="A FastAPI backend for AI chat applications",
    version="1.0.0"
)

app.include_router(router)