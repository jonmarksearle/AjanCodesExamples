from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from app.models.weather import Weather


class City(Base):
    __tablename__ = "cities"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True, index=True)
    name: Mapped[str] = mapped_column(index=True)
    country: Mapped[str] = mapped_column(index=True)
    population: Mapped[str] = mapped_column(nullable=True)
    weather_records: Mapped[list[Weather]] = relationship(
        "Weather", back_populates="city"
    )
