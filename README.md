## Vehicle Scheduler Backend
# Vehicle Maintenance Scheduler Microservice

A FastAPI-based microservice responsible for creating and scheduling vehicle maintenance tasks based on depot capacity and mechanic availability.

---

# Features

* Create vehicle maintenance tasks
* Automatically generate unique task IDs
* View all maintenance tasks
* View available depots
* Schedule tasks according to priority
* Allocate mechanic hours efficiently
* REST API implementation using FastAPI
* Interactive API documentation with Swagger UI

---

# Tech Stack

* Python 3.10+
* FastAPI
* Pydantic
* Uvicorn
* UUID
* REST API

---

# Project Structure

```text
vehicle_scheduler/

├── app/
│   ├── main.py
│   ├── routes.py
│   ├── schema.py
│   ├── scheduler.py
│   ├── logger.py
│
├── requirements.txt
├── README.md
```

---

# Installation

Clone the repository

```bash
git clone <repository_url>

cd vehicle_scheduler
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Application

Start the FastAPI server

```bash
uvicorn app.main:app --reload
```

Application URL

```text
http://127.0.0.1:8000
```

Swagger Documentation

```text
http://127.0.0.1:8000/docs
```

ReDoc Documentation

```text
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

## Create Maintenance Task

### POST `/task`

Request Body

```json
{
    "duration": 4,
    "impact": 90
}
```

Response

```json
{
    "taskid": "9d27f1cc-a9b7-4b4e-bcef-f65a9e32fca1",
    "duration": 4,
    "impact": 90
}
```

---

## Get All Tasks

### GET `/tasks`

Response

```json
[
    {
        "taskid": "1234",
        "duration": 5,
        "impact": 95
    }
]
```

---

## Get Available Depots

### GET `/depots`

Response

```json
[
    {
        "ID": 1,
        "mechanicHours": 8
    },
    {
        "ID": 2,
        "mechanicHours": 10
    }
]
```

---

## Schedule Tasks

### GET `/schedule`

Response

```json
[
    {
        "taskid": "1234",
        "depot_id": 1,
        "duration": 5,
        "impact": 95,
        "status": "Scheduled"
    }
]
```

---

# Scheduling Strategy

The scheduler follows a simple priority-based allocation approach.

Rules:

* Tasks are sorted by impact score.
* Higher impact tasks are scheduled first.
* Depots are checked for available mechanic hours.
* Tasks are assigned to the first depot with sufficient capacity.
* If no depot has enough available hours, the task remains pending.

---

# Example Workflow

Step 1: Create maintenance tasks.

Step 2: Retrieve existing tasks.

Step 3: Fetch available depots.

Step 4: Run the scheduler.

Step 5: Receive scheduled assignments.

---





