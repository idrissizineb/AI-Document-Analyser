from fastapi import FastAPI

from app.routes.summarize import router as summarize_router
from app.routes.health import router as health_router

app=FastAPI()

app.include_router(health_router)
app.include_router(summarize_router)