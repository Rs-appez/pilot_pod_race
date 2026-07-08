import uuid
from random import randint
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

    pilot: Mapped[Pilot | None] = relationship(
        "Pilot", back_populates="pod", uselist=False
    )
    parts: Mapped[list["Part"]] = relationship("Part", back_populates="pod")

    @classmethod
    def generate(cls) -> "Pod":
        """
        Generate a new Pod instance with random values.
        """
        return cls(
            name=f"Pod n° {uuid.uuid4().hex[:8]}",
            vitesse_base=randint(1000, 2000) / 10.0,
            maniabilite_base=randint(0, 100) / 10.0,
            blindage=randint(0, 100) / 10.0,
        )

    @property
    def vitesse(self) -> float:
        """
        Calculate the current speed of the pod based on its base speed and parts.
        """
        return self.vitesse_base + sum(part.boost_vitesse for part in self.parts)

    @property
    def maniabilite(self) -> float:
        """
        Calculate the current maneuverability of the pod based on its base maneuverability and parts.
        """
        return self.maniabilite_base + sum(
            part.boost_maniabilite for part in self.parts
        )

    def assign_part(self, part: "Part") -> None:
        """
        Assign a part to the pod.
        """
        if part.pod_id is not None:
            raise ValueError("Part is already assigned to a pod.")
        if len(self.parts) >= 3:
            raise ValueError("Cannot assign more than 3 parts to a pod.")
        if self.pilot is None:
            raise ValueError("Cannot assign a part to a pod without a pilot.")

        self.pilot.pay(part.prix)
        part.pod_id = self.id
        self.parts.append(part)
