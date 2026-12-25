from fastapi import FastAPI

from app.core.lifespan import lifespan
from app.routers import fund

from fastapi.openapi.utils import get_openapi
from app.core.utils import convert_nullable_schemas
from fastapi.middleware.cors import CORSMiddleware

def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
        servers=app.servers
    )
    openapi_schema = convert_nullable_schemas(openapi_schema)

    openapi_schema["openapi"] = "3.0.3"
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema



app = FastAPI(
    title="Fund API",
    description="API for Morningstar fund data",
    version="0.0.1",
    servers=[
        {
            "url": "https://mstarpy-api-902591941931.europe-west1.run.app",
            "description": "Production API"
        },
        {
            "url": "http://localhost:8080",
            "description": "Local Testing"
        }
    ],
    lifespan=lifespan
)

app.openapi = custom_openapi

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://albertine.mael-jourdain.workers.dev",
        "https://www.albertine.io",
        "https://albertine.io",
        "http://localhost:5173",
    ],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(fund.router)
