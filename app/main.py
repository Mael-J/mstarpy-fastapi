from fastapi import FastAPI

from app.core.lifespan import lifespan
from app.routers import fund


app = FastAPI(
    title="Fund API",
    description="API for Morningstar fund data",
    version="0.0.1",
    lifespan=lifespan
)


app.include_router(fund.router)
