from __future__ import annotations

from app.database.session import sessionmanager
from app.exceptions.exceptions import ServiceError
from app.models import Base


async def create_tables() -> None:
    engine = sessionmanager.engine
    if engine is None:
        raise ServiceError("Database engine is not initialised.")

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
