from fastapi import APIRouter, Depends, HTTPException, Query

from dto import PartCreateDTO, PartResponseDTO
from repositories import PartRepository, PodRepository

part_router = APIRouter(prefix="/parts", tags=["Parts"])


@part_router.get("/", response_model=list[PartResponseDTO])
async def get_parts(part_repository: PartRepository = Depends()):
    parts = part_repository.get_all_parts()
    return parts


@part_router.get("/free", response_model=list[PartResponseDTO])
async def get_free_parts(part_repository: PartRepository = Depends()):
    free_parts = part_repository.get_all_free_parts()
    return free_parts


@part_router.get("/{part_id}", response_model=PartResponseDTO)
async def get_part(part_id: int, part_repository: PartRepository = Depends()):
    part = part_repository.get_part_by_id(part_id)
    if not part:
        raise HTTPException(status_code=404, detail="Part not found")
    return part


@part_router.post("/", response_model=PartResponseDTO, status_code=201)
async def create_part(
    part_dto: PartCreateDTO,
    part_repository: PartRepository = Depends(),
):
    part = part_repository.create_part(part_dto)
    return part


@part_router.patch("/{part_id}", response_model=PartResponseDTO)
async def update_part(
    part_id: int,
    pod_id: int = Query(),
    part_repository: PartRepository = Depends(),
    pod_repository: PodRepository = Depends(),
):
    part = part_repository.get_part_by_id(part_id)
    if not part:
        raise HTTPException(status_code=404, detail="Part not found")
    if not part.is_free:
        raise HTTPException(status_code=400, detail="Part is already assigned to a pod")

    pod = pod_repository.get_pod_by_id(pod_id)
    if not pod:
        raise HTTPException(status_code=404, detail="Pod not found")

    part.pod_id = pod_id
    updated_part = part_repository.update_part(part)
    return updated_part
