from fastapi import FastAPI
from app.routes.search import router as search_router

from app.routes.health import router as health_router
from app.routes.chat import router as chat_router
from app.routes.load import router as load_router
from app.routes.ingest import router as ingest_router
from app.routes.rag import router as rag_router
from app.routes.upload import router as upload_router
from app.routes.documents import (
    router as documents_router
)

from app.routes.delete import (
    router as delete_router
)
app = FastAPI(
    title="Knowledge Assistant AI Service",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(chat_router)
app.include_router(search_router)
app.include_router(load_router)
app.include_router(ingest_router)
app.include_router(rag_router)
app.include_router(upload_router)


from app.routes.documents import (
    router as documents_router
)

from app.routes.delete import (
    router as delete_router
)

@app.get("/")
def root():
    return {
        "application": "Knowledge Assistant AI Service",
        "version": "1.0.0"
    }