from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.base import Base
from models.pilots import Pilot

if TYPE_CHECKING:
    from .parts import Part


class Pod(Base):
    __tablename__ = "pods"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    vitesse_base: Mapped[float] = mapped_column(nullable=False)
    maniabilite_base: Mapped[float] = mapped_column(nullable=False)
    blindage: Mapped[float] = mapped_column(nullable=False)
    pilot_id: Mapped[int] = mapped_column(
        ForeignKey("pilots.id"), nullable=True, default=None
    )

    pilot: Mapped[Pilot] = relationship("Pilot", back_populates="pod", uselist=False)
    parts: Mapped[list["Part"]] = relationship("Part", back_populates="pod")
