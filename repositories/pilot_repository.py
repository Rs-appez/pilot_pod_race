from fastapi import Depends
from sqlalchemy import select, Sequence
from sqlalchemy.orm import Session

from models import Pilot
from models.base import get_session


class PilotRepository:
    def __init__(self, session: Session = Depends(get_session)):
        self._session = session

    def get_pilot_by_id(self, pilot_id: int) -> Pilot | None:
        stmt = select(Pilot).where(Pilot.id == pilot_id)
        return self._session.scalars(stmt).one_or_none()

    def get_all_pilots(self) -> Sequence[Pilot]:
        stmt = select(Pilot)
        return self._session.scalars(stmt).all()

    def create_pilot(self, pilot: Pilot) -> Pilot:
        self._session.add(pilot)
        self._session.commit()
        self._session.refresh(pilot)
        return pilot
