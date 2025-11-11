from __future__ import annotations

from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .base import Base

if TYPE_CHECKING:
    from app.models.city import City


class Weather(Base):
    __tablename__ = "weather"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    temperature: Mapped[int] = mapped_column(index=True)
    humidity: Mapped[int] = mapped_column(index=True)
    description: Mapped[str] = mapped_column(index=True)

    city_id: Mapped[int] = mapped_column(
        ForeignKey("cities.id"), index=True, nullable=False
    )
    city: Mapped["City"] = relationship(
        "City", back_populates="weather_records", lazy="joined"
    )
