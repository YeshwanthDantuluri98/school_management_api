from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.config import DATABASE_URL

engine = create_async_engine(
    DATABASE_URL, echo=True
)

AsyncSessionLocal = async_sessionmaker(
    bind = engine, class_=AsyncSession, expire_on_commit=False, autoflush=False, autocommit=False
)

Base = declarative_base()

async def get_db():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception as e:
            await session.rollback()
            raise e


'''
Flow 
API Request -> get_db() creates DB session -> yeild session gives DB session to Route -> route uses db -> route finished -> get_db() continues after yeild -> session closes automcatically
'''