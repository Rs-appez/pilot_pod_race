from dto import RaceCreateDTO
from sqlalchemy import Sequence, select
from models import Race
from models.base import get_session
from fastapi import Depends
from sqlalchemy.orm import Session


class RaceRepository:
    def __init__(self, session: Session = Depends(get_session)):
        self._session = session

    def get_race_by_id(self, race_id: int) -> Race | None:
        return self._session.get(Race, race_id)

    def get_all_races(self) -> Sequence[Race]:
        stmt = select(Race)
        return self._session.scalars(stmt).all()

    def create_race(self, race: Race | RaceCreateDTO) -> Race:
        if isinstance(race, RaceCreateDTO):
            race = Race(**race.model_dump())

        self._session.add(race)
        self._session.commit()
        self._session.refresh(race)
        return race
