from typing import Annotated, AsyncGenerator
from fastapi import Depends
from app_core.models import Session
from sqlalchemy.ext.asyncio import AsyncSession


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with Session() as session:
        yield session


SessionDependency = Annotated[AsyncSession, Depends(get_session)]
# Этот код реализует паттерн Dependency Injection для автоматического 
# управления подключениями к базе данных в FastAPI. 