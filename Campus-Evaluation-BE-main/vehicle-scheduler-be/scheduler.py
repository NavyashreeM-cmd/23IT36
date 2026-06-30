from models import Depot, VehicleTask

def schedule_tasks(tasks, depots):

    tasks = sorted(
        tasks,
        key=lambda x: x.impact,
        reverse=True
    )

    scheduled = []

    for task in tasks:

        allocated = False

        for depot in depots:

            if depot.mechanicHours >= task.duration:

                depot.mechanicHours -= task.duration

                scheduled.append({

                    "taskid": task.taskid,

                    "depot_id": depot.id,

                    "duration": task.duration,

                    "impact": task.impact

                })

                allocated = True

                break

        if not allocated:

            scheduled.append({

                "taskid": task.taskid,

                "status": "Pending"

            })

    return scheduled