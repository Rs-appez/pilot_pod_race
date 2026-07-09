from broker import BrokerManager
from fastapi import APIRouter, Depends, HTTPException, Query

from dto import PartCreateDTO, PartResponseDTO, PartPurchaseDTO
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
    pod = pod_repository.get_pod_by_id(pod_id)
    if pod is None:
        raise HTTPException(status_code=404, detail="Pod not found")

    try:
        pod.assign_part(part)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    updated_part = part_repository.update_part(part)
    try:
        if not pod.pilot:
            raise HTTPException(status_code=400, detail="Pod has no pilot assigned")
        purchase_dto = PartPurchaseDTO(
            pilot_name=pod.pilot.nom,
            part_name=part.name,
            price_paid=part.prix,
            remaining_credits=pod.pilot.credit,
        )
        BrokerManager.publish_message("market.purchase", purchase_dto.model_dump())
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Failed to publish message: {str(e)}"
        )

    return updated_part
