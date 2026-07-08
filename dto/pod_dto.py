from pydantic import BaseModel

from dto import PilotResponseDTO


class PodCreateDTO(BaseModel):
    name: str
    vitesse_base: float
    maniabilite_base: float
    blindage: float
    pilot_id: int | None = None


class PodResponseDTO(BaseModel):
    id: int
    name: str
    vitesse_base: float
    maniabilite_base: float
    blindage: float
    pilot: PilotResponseDTO | None = None

    class Config:
        from_attributes = True
