import json
import urllib.error
import urllib.request
from typing import Any, Dict

from fastapi import FastAPI, HTTPException

LOG_SERVER_URL = "http://4.224.186.213/test-logs"


def Log(stack: str, level: str, package: str, message: str) -> Dict[str, Any]:
    """Send a log entry to the test server.

    Payload shape:
        {"stack": ..., "level": ..., "package": ..., "message": ...}
    """
    payload = {
        "stack": stack,
        "level": level,
        "package": package,
        "message": message,
    }
    request = urllib.request.Request(
        LOG_SERVER_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            body = response.read().decode("utf-8")
            try:
                return json.loads(body)
            except json.JSONDecodeError:
                return {"status": response.status, "body": body}
    except urllib.error.HTTPError as error:
        return {
            "error": f"HTTP {error.code}: {error.reason}",
            "body": error.read().decode("utf-8", errors="ignore"),
        }
    except urllib.error.URLError as error:
        return {"error": str(error)}


from vehicle_scheduler_be.schema import VehicleTaskCreate, VehicleTask
import uuid


app = FastAPI(
    title="Vehicle Maintanance Schedular Microservice",
    description="This microservice is responsible for scheduling the maintanance of vehicles",
    version="1.0.0",
)


@app.post("/task", response_model=VehicleTask)
def create_vehicle_task(payload: VehicleTaskCreate):
    # Backend generates taskid
    return VehicleTask(taskid=str(uuid.uuid4()), duration=payload.duration, impact=payload.impact)




