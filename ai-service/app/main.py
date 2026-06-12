from fastapi import FastAPI
from app.routes.search import router as search_router

from app.routes.health import router as health_router
from app.routes.chat import router as chat_router
from app.routes.load import router as load_router
from app.routes.ingest import router as ingest_router

app = FastAPI(
    title="Knowledge Assistant AI Service",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(search_router)
app.include_router(load_router)
app.include_router(ingest_router)

@app.get("/")
def root():
    return {
        "application": "Knowledge Assistant AI Service",
        "version": "1.0.0"
    }