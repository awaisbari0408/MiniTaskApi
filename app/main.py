from fastapi import FastAPI
from .routes import router

# Fast API app
app = FastAPI(title="Mini Task API")

# App router
app.include_router(router)