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
    credit: Mapped[int] = mapped_column(nullable=False, default=1_000)
    statut: Mapped[PilotStatut] = mapped_column(
        nullable=False, default=PilotStatut.ACTIF
    )
    niveau: Mapped[PilotNiveau] = mapped_column(
        nullable=False, default=PilotNiveau.DEBUTANT
    )

    pod: Mapped["Pod"] = relationship("Pod", uselist=False, back_populates="pilot")

    def pay(self, amount: float) -> None:
        """
        Deduct the specified amount from the pilot's credit.
        Raises a ValueError if the amount is greater than the available credit.
        """
        if amount > self.credit:
            raise ValueError("Insufficient credit")
        self.credit -= amount
