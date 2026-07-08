from pydantic import BaseModel

from dto import PodResponseDTO
from enums import PartType


class PartDTO(BaseModel):
    id: int
    nom: str
    type: PartType
    boost_vitesse: float
    boost_maniabilite: float
    prix: float
    pod: PodResponseDTO | None = None

    model_config = {
        "from_attributes": True,
        "use_enum_values": True,
    }
