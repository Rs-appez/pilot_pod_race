from dto import PodCreateDTO
from fastapi import Depends
from sqlalchemy import select, Sequence
from sqlalchemy.orm import Session

from models import Pod
from models.base import get_session


class PodRepository:
    def __init__(self, session: Session = Depends(get_session)):
        self._session = session

    def get_pod_by_id(self, pod_id: int) -> Pod | None:
        stmt = select(Pod).where(Pod.id == pod_id)
        return self._session.scalars(stmt).one_or_none()

    def get_all_pods(self) -> Sequence[Pod]:
        stmt = select(Pod)
        return self._session.scalars(stmt).all()

    def create_pod(self, pod: PodCreateDTO | Pod) -> Pod:
        if isinstance(pod, PodCreateDTO):
            pod = Pod(**pod.model_dump())

        self._session.add(pod)
        self._session.commit()
        self._session.refresh(pod)
        return pod
