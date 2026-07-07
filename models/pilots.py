from typing import TYPE_CHECKING

from sqlalchemy.orm import Mapped, mapped_column, relationship

from enums import PilotNiveau, PilotStatut

from .base import Base

if TYPE_CHECKING:
    from .pods import Pod


class Pilot(Base):
    __tablename__ = "pilots"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    nom: Mapped[str] = mapped_column(nullable=False)
    espece: Mapped[str] = mapped_column(nullable=False)
    credit: Mapped[int] = mapped_column(nullable=False, default=0)
    statut: Mapped[PilotStatut] = mapped_column(
        nullable=False, default=PilotStatut.ACTIF
    )
    niveau: Mapped[PilotNiveau] = mapped_column(nullable=False)

    pod: Mapped["Pod"] = relationship("Pod", uselist=False, back_populates="pilote")
