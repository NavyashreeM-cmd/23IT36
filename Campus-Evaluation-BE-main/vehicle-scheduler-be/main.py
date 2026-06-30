from fastapi import FastAPI
from models import *
from scheduler import schedule_tasks
import uuid

app = FastAPI(
    title="Vehicle Scheduler API",
    description="API for scheduling vehicle tasks based on depot availability and task impact.",
    version="1.0.0"
)

tasks = []

depots = [

    Depot(id=1, mechanicHours=8),
    Depot(id=2, mechanicHours=10),
    Depot(id=3, mechanicHours=6)

]


@app.post("/task")

def create_task(payload: VehicleTaskCreate):

    task = VehicleTask(

        taskid=str(uuid.uuid4()),

        duration=payload.duration,

        impact=payload.impact

    )

    tasks.append(task)

    return task


@app.get("/schedule")

def get_schedule():

    return schedule_tasks(tasks, depots)