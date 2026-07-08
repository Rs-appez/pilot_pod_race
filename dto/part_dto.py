from pydantic import BaseModel

from dto import PodResponseDTO
from enums import PartType


class PartCreateDTO(BaseModel):
    nom: str
    type: PartType
    boost_vitesse: float
    boost_maniabilite: float
    prix: float

    class Config:
        from_attributes = True
        use_enum_values = True


class PartResponseDTO(BaseModel):
    id: int
    nom: str
    type: PartType
    boost_vitesse: float
    boost_maniabilite: float
    prix: float
    pod: PodResponseDTO | None = None

    class Config:
        from_attributes = True
        use_enum_values = True
