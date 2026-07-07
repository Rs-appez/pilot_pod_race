from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from enums import BetStatut
from models import Pilot, Race

from .base import Base


class Bet(Base):
    __tablename__ = "bets"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    race_id: Mapped[int] = mapped_column(ForeignKey("races.id"), nullable=False)
    pilot_id: Mapped[int] = mapped_column(ForeignKey("pilots.id"), nullable=False)
    parieur: Mapped[str] = mapped_column(nullable=False)
    somme_mise: Mapped[int] = mapped_column(nullable=False)
    cote_verrouillee: Mapped[float] = mapped_column(nullable=False)
    status: Mapped[BetStatut] = mapped_column(
        nullable=False, default=BetStatut.EN_ATTENTE
    )

    race: Mapped[Race] = relationship("Race", lazy="selectin")
    pilot: Mapped[Pilot] = relationship("Pilot", lazy="selectin")
