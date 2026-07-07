from pydantic import BaseModel

from enums import PilotNiveau, PilotStatut


class PilotCreateDTO(BaseModel):
    nom: str
    espece: str
    credit: int
    statut: PilotStatut
    niveau: PilotNiveau


class PilotResponseDTO(BaseModel):
    id: int
    nom: str
    espece: str
    credit: int
    statut: PilotStatut
    niveau: PilotNiveau

    class Config:
        from_attributes = True
        use_enum_values = True
