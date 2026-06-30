from pydantic import BaseModel, Field


class Depots(BaseModel):
    ID: int
    mechanicHours: int


class VehicleTaskCreate(BaseModel):
    """Client input. Backend generates the taskid."""

    duration: float = Field(..., gt=0)
    impact: float


class VehicleTask(VehicleTaskCreate):
    """Backend output including generated taskid."""

    taskid: str

    

