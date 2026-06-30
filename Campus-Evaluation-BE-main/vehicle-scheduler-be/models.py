from pydantic import BaseModel, Field

class Depot(BaseModel):
    id: int
    mechanicHours: int


class VehicleTaskCreate(BaseModel):
    duration: float = Field(..., gt=0)
    impact: float = Field(..., gt=0)


class VehicleTask(VehicleTaskCreate):
    taskid: str


class ScheduledTask(VehicleTask):
    depot_id: int