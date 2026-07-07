from sqlalchemy.orm import Mapped, mapped_column

from enums import Dangerosite, RaceStatut
from models.base import Base


class Race(Base):
    __tablename__ = "races"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    dangerosite: Mapped[Dangerosite] = mapped_column(nullable=False)
    prix_inscription: Mapped[float] = mapped_column(nullable=False)
    cashprize: Mapped[float] = mapped_column(nullable=False)
    statut: Mapped[RaceStatut] = mapped_column(
        nullable=False, default=RaceStatut.INSCRIPTIONS
    )
