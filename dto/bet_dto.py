from pydantic import BaseModel

from dto import PilotResponseDTO, RaceDTO
from enums import BetStatut


class BetDTO(BaseModel):
    id: int
    race: RaceDTO
    pilot: PilotResponseDTO
    montant: float
    parieur: str
    somme_mise: int
    cote_verrouillee: float
    status: BetStatut

    model_config = {
        "from_attributes": True,
        "use_enum_values": True,
    }
