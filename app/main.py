from fastapi import FastAPI

from app.api.routes import availability_slots, health
from app.db.database import create_database_tables


app = FastAPI(
    title="Local Availability API",
    version="0.1.0",
)


@app.on_event("startup")
def on_startup():
    create_database_tables()


app.include_router(health.router)
app.include_router(availability_slots.router)