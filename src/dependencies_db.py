from typing import Annotated
from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.database import async_session_factory, sync_session_factory


async def get_async_session():
    async with async_session_factory() as session:
        yield session

def get_sync_session():
    with sync_session_factory() as session:
        yield session


AsyncSessionDep = Annotated[AsyncSession, Depends(get_async_session)]
