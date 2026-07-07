from pydantic import BaseModel

from enums import Dangerosite, RaceStatut


class RaceDTO(BaseModel):
    id: int
    name: str
    dangerosite: Dangerosite
    prix_inscription: float
    cashprize: float
    statut: RaceStatut

    model_config = {
        "from_attributes": True,
        "use_enum_values": True,
    }
