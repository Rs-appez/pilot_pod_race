from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from enums import PartType
from models.base import Base

if TYPE_CHECKING:
    from .pods import Pod


class Part(Base):
    __tablename__ = "parts"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    type: Mapped[PartType] = mapped_column(nullable=False)
    boost_vitesse: Mapped[float] = mapped_column(nullable=False, default=0.0)
    boost_maniabilite: Mapped[float] = mapped_column(nullable=False, default=0.0)
    prix: Mapped[float] = mapped_column(nullable=False, default=0)
    pod_id: Mapped[int | None] = mapped_column(
        ForeignKey("pods.id"), nullable=True, default=None
    )

    pod: Mapped["Pod"] = relationship("Pod", lazy="joined", back_populates="parts")

    @property
    def is_free(self) -> bool:
        """
        Check if the part is free (not assigned to any pod).
        """
        return self.pod_id is None
