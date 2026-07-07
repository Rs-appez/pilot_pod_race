from fastapi import APIRouter


pilot_router = APIRouter(prefix="/pilots", tags=["Pilots"])


@pilot_router.get("/")
async def get_pilots():
    return {"message": "List of pilots"}


@pilot_router.get("/{pilot_id}")
async def get_pilot(pilot_id: int):
    return {"message": f"Details of pilot {pilot_id}"}
