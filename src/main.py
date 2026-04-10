from fastapi import FastAPI
from src.database import async_engine, Base
from src.routers import router as weather_router
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from src.config import logger, settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with async_engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router=weather_router)

logger.info(settings.DB_USER)
logger.info(settings.DB_PASS)
logger.info(settings.DB_HOST)
logger.info(settings.database_url_async)
logger.info(settings.database_url_sync)
