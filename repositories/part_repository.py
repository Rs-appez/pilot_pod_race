from fastapi import Depends
from sqlalchemy import Sequence, select
from sqlalchemy.orm import Session

from dto import PartCreateDTO
from models import Part
from models.base import get_session


class PartRepository:
    def __init__(self, session: Session = Depends(get_session)):
        self._session = session

    def get_part_by_id(self, part_id: int) -> Part | None:
        return self._session.get(Part, part_id)

    def get_all_parts(self) -> Sequence[Part]:
        stmt = select(Part)
        return self._session.scalars(stmt).all()

    def get_all_free_parts(self) -> Sequence[Part]:
        stmt = select(Part).where(Part.pod_id == None)
        return self._session.scalars(stmt).all()

    def create_part(self, part: Part | PartCreateDTO) -> Part:
        if isinstance(part, PartCreateDTO):
            part = Part(**part.model_dump())

        self._session.add(part)
        self._session.commit()
        self._session.refresh(part)
        return part

    def update_part(self, part: Part) -> Part:
        self._session.add(part)
        self._session.commit()
        self._session.refresh(part)
        return part
