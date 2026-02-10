from fastapi import FastAPI
from .config.config import PROJECT_NAME, API_STR, OPENAPI_URL, DOCS_URL, REDOC_URL
from .api.api import api_router

def create_app() -> FastAPI:
    app = FastAPI(
        title=PROJECT_NAME,
        docs_url=DOCS_URL,
        openapi_url=OPENAPI_URL,
        redoc_url=REDOC_URL,
    )
    app.include_router(api_router, prefix=API_STR)

    return app