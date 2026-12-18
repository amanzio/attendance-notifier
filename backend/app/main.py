from fastapi import FastAPI

from app.routers.auth import router as auth_router
from app.routers.health import router as health_router
from app.routers.participation import router as participation_router
from app.routers.schedule import account
from app.routers.schedule import router as schedule_router

app = FastAPI(title="attandance-notifer")
app.include_router(health_router, prefix="/api")
app.include_router(schedule_router, prefix="/api")
app.get("/api/auth/me")(account)
app.include_router(auth_router, prefix="/api")
app.include_router(participation_router, prefix="/api")
