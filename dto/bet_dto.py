from pydantic import BaseModel

from dto import PilotResponseDTO, RaceResponseDTO
from enums import BetStatut


class BetDTO(BaseModel):
    id: int
    race: RaceResponseDTO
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
