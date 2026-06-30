from fastapi import APIRouter
from typing import List
import uuid

try:
    from .models import (
        VehicleTaskCreate,
        VehicleTask,
        Depots
    )
except ImportError:
    from models import (
        VehicleTaskCreate,
        VehicleTask,
        Depots
    )

router = APIRouter()

# Temporary in-memory storage
tasks: List[VehicleTask] = []

depots = [
    Depots(ID=1, mechanicHours=8),
    Depots(ID=2, mechanicHours=10),
    Depots(ID=3, mechanicHours=6),
]


@router.post(
    "/task",
    response_model=VehicleTask,
    tags=["Vehicle Tasks"]
)
def create_vehicle_task(payload: VehicleTaskCreate):

    task = VehicleTask(
        taskid=str(uuid.uuid4()),
        duration=payload.duration,
        impact=payload.impact
    )

    tasks.append(task)

    return task


@router.get(
    "/tasks",
    response_model=List[VehicleTask],
    tags=["Vehicle Tasks"]
)
def get_tasks():

    return tasks


@router.get(
    "/depots",
    response_model=List[Depots],
    tags=["Depots"]
)
def get_depots():

    return depots


@router.get(
    "/schedule",
    tags=["Scheduler"]
)
def schedule_tasks():

    sorted_tasks = sorted(
        tasks,
        key=lambda x: x.impact,
        reverse=True
    )

    available_depots = [
        Depots(
            ID=d.ID,
            mechanicHours=d.mechanicHours
        )
        for d in depots
    ]

    scheduled = []

    for task in sorted_tasks:

        assigned = False

        for depot in available_depots:

            if depot.mechanicHours >= task.duration:

                depot.mechanicHours -= task.duration

                scheduled.append({

                    "taskid": task.taskid,

                    "depot_id": depot.ID,

                    "duration": task.duration,

                    "impact": task.impact,

                    "status": "Scheduled"

                })

                assigned = True

                break

        if not assigned:

            scheduled.append({

                "taskid": task.taskid,

                "duration": task.duration,

                "impact": task.impact,

                "status": "Pending"

            })

    return scheduled