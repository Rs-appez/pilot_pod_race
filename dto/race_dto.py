from pydantic import BaseModel

from enums import Dangerosite, RaceStatut


class RaceCreateDTO(BaseModel):
    name: str
    dangerosite: Dangerosite
    prix_inscription: float
    cashprize: float

    class Config:
        from_attributes = True
        use_enum_values = True


class RaceResponseDTO(BaseModel):
    id: int
    name: str
    dangerosite: Dangerosite
    prix_inscription: float
    cashprize: float
    statut: RaceStatut

    class Config:
        from_attributes = True
        use_enum_values = True
