
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlmodel import SQLModel
from config import settings
# Create a database engine to connect with database
engine = create_async_engine(
    url=settings.POSTGRES_URL,
    echo=True,
)


async def create_db_tables():
    async with engine.begin() as connection:
        from .models import Shipment 
        await connection.run_sync(SQLModel.metadata.create_all)
        


# Session factory (created once, reused for every request)
async_session = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


# Session to interact with database
async def get_session():
    async with async_session() as session:
        yield session
