from pydantic import BaseModel

from dto import PilotResponseDTO, RaceResponseDTO
from enums import BetStatut


class BetCreateDTO(BaseModel):
    race_id: int
    pilot_id: int
    montant: float
    parieur: str
    somme_mise: int

    class Config:
        from_attributes = True


class BetResponseDTO(BaseModel):
    id: int
    race: RaceResponseDTO
    pilot: PilotResponseDTO
    montant: float
    parieur: str
    somme_mise: int
    cote_verrouillee: float
    status: BetStatut

    class Config:
        from_attributes = True
        use_enum_values = True
