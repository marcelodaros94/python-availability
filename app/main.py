from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import availability_slots, health
from app.core.config import settings
from app.db.database import create_database_tables


app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.frontend_url,
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    create_database_tables()


app.include_router(
    health.router,
    prefix=settings.api_v1_prefix,
)

app.include_router(
    availability_slots.router,
    prefix=settings.api_v1_prefix,
)