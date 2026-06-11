from fastapi import FastAPI

from app.routes.health import router as health_router
from app.routes.chat import router as chat_router

app = FastAPI(
    title="Knowledge Assistant AI Service",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(chat_router)

@app.get("/")
def root():
    return {
        "application": "Knowledge Assistant AI Service",
        "version": "1.0.0"
    }