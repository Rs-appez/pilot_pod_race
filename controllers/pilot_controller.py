from queryParam import PilotQueryParam
from models import Pod
from fastapi import APIRouter, Depends, HTTPException, Query

from dto import PilotCreateDTO, PilotResponseDTO
from repositories import PilotRepository, PodRepository

pilot_router = APIRouter(prefix="/pilots", tags=["Pilots"])


@pilot_router.get("/", response_model=list[PilotResponseDTO])
async def get_pilots(
    sort: PilotQueryParam = Depends(),
    pilot_repository: PilotRepository = Depends(),
):
    pilots = pilot_repository.get_all_pilots(
        sort_field=sort.sort_field, sort_order=sort.sort_order
    )
    return pilots


@pilot_router.get("/{pilot_id}", response_model=PilotResponseDTO)
async def get_pilot(
    pilot_id: int, pilot_repository: PilotRepository = Depends(PilotRepository)
):
    pilot = pilot_repository.get_pilot_by_id(pilot_id)
    if not pilot:
        raise HTTPException(status_code=404, detail="Pilot not found")
    return pilot


@pilot_router.post("/", response_model=PilotResponseDTO, status_code=201)
async def create_pilot(
    pilot_dto: PilotCreateDTO,
    pilot_repository: PilotRepository = Depends(PilotRepository),
    pod_repository: PodRepository = Depends(PodRepository),
):
    pilot = pilot_repository.create_pilot(pilot_dto)
    pod = Pod.generate()
    pod.pilot_id = pilot.id
    pod_repository.create_pod(pod)

    return pilot
