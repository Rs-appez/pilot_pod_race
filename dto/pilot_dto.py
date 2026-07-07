from pydantic import BaseModel

from enums import PilotNiveau, PilotStatut


class PilotDTO(BaseModel):
    id: int
    nom: str
    espece: str
    credit: int
    statut: PilotStatut
    niveau: PilotNiveau

    model_config = {
        "from_attributes": True,
        "use_enum_values": True,
    }
