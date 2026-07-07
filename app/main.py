from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.api.routes import router
from app.core.config import settings
from app.core.logging_config import logger
from app.api.v1.startup import router as startup_router
from app.api.v1.upload import router as upload_router
from app.api.v1.system import router as system_router
from frontend.views import router as frontend_router
from app.database.database import Base
from app.database.database import engine
from starlette.middleware.sessions import SessionMiddleware
import app.database.models
from app.api.v1.auth import router as auth_router
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
)
app.add_middleware(

    SessionMiddleware,

    secret_key="startup_due_diligence_secret_key",

)
Base.metadata.create_all(

    bind=engine,

)


app.mount(
    "/static",
    StaticFiles(directory="frontend/static"),
    name="static",
)
app.include_router(frontend_router)
app.include_router(router)
app.include_router(system_router)
app.include_router(startup_router)
app.include_router(auth_router)




logger.info("Startup Due Diligence AI application is starting.")