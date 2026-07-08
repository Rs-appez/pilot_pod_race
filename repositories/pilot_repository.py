from fastapi import Depends
from sqlalchemy import Sequence, select
from sqlalchemy.orm import Session

from dto import PilotCreateDTO
from models import Pilot
from models.base import get_session


class PilotRepository:
    def __init__(self, session: Session = Depends(get_session)):
        self._session = session

    def get_pilot_by_id(self, pilot_id: int) -> Pilot | None:
        stmt = select(Pilot).where(Pilot.id == pilot_id)
        return self._session.scalars(stmt).one_or_none()

    def get_all_pilots(
        self, sort_field: str | None, sort_order: str
    ) -> Sequence[Pilot]:
        stmt = select(Pilot)
        if sort_field:
            sort_column = getattr(Pilot, sort_field)
            stmt = stmt.order_by(
                sort_column.desc() if sort_order == "desc" else sort_column.asc()
            )
        return self._session.scalars(stmt).all()

    def create_pilot(self, pilot_dto: PilotCreateDTO) -> Pilot:
        pilot = Pilot(**pilot_dto.model_dump())
        self._session.add(pilot)
        self._session.commit()
        self._session.refresh(pilot)
        return pilot
