from pydantic import BaseModel


class PartPurchaseDTO(BaseModel):
    pilot_name: str
    part_name: str
    price_paid: float
    remaining_credits: float

    event: str = "PART_PURCHASED"
