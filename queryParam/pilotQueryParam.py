from models import Pilot
from pydantic import BaseModel, field_validator


class PilotQueryParam(BaseModel):
    sort: str | None = None

    @field_validator("sort")
    @classmethod
    def validate_sort_by(cls, v):
        if not v:
            return v

        field_name = v.lstrip("-")

        if not hasattr(Pilot, field_name):
            raise ValueError(f"Invalid sort field: {field_name}")

        return v

    @property
    def sort_field(self) -> str | None:
        return self.sort.lstrip("-") if self.sort else None

    @property
    def sort_order(self) -> str:
        return "desc" if self.sort and self.sort.startswith("-") else "asc"
