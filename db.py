from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from config import settings

async_engine = create_async_engine(
    settings.ASYNC_POSTGRES_LINK,
    echo=False
)

async_session = async_sessionmaker(async_engine)
