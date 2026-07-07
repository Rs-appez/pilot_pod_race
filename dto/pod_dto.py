from pydantic import BaseModel

from dto import PilotDTO


class PodDTO(BaseModel):
    id: int
    name: str
    vitesse_base: float
    maniabilite_base: float
    blindage: float
    pilot: PilotDTO | None = None

    model_config = {
        "from_attributes": True,
    }
