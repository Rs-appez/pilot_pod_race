from fastapi import APIRouter, Depends, HTTPException

from dto import RaceResponseDTO, RaceCreateDTO
from repositories import RaceRepository

race_router = APIRouter(prefix="/races", tags=["Races"])


@race_router.get("/", response_model=list[RaceResponseDTO])
async def get_races(race_repository: RaceRepository = Depends()):
    return race_repository.get_all_races()


@race_router.get("/{race_id}", response_model=RaceResponseDTO)
async def get_race(race_id: int, race_repository: RaceRepository = Depends()):
    race = race_repository.get_race_by_id(race_id)
    if not race:
        raise HTTPException(status_code=404, detail="Race not found")
    return race


@race_router.post("/", response_model=RaceResponseDTO, status_code=201)
async def create_race(
    race_dto: RaceCreateDTO,
    race_repository: RaceRepository = Depends(),
):

    return race_repository.create_race(race_dto)
