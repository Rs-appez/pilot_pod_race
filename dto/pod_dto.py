from pydantic import BaseModel

from dto import PilotResponseDTO


class PodDTO(BaseModel):
    id: int
    name: str
    vitesse_base: float
    maniabilite_base: float
    blindage: float
    pilot: PilotResponseDTO | None = None

    model_config = {
        "from_attributes": True,
    }
