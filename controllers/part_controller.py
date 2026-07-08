from fastapi import APIRouter, Depends, HTTPException

from dto import PartCreateDTO, PartResponseDTO
from repositories import PartRepository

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
