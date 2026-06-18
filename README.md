# Flask SQLAlchemy Workout API

A workout tracking REST API built with Flask, SQLAlchemy, Marshmallow, and SQLite.

## Features

- Track workouts and exercises
- Store sets, reps, and weight data
- SQLAlchemy relationships
- Validation with SQLAlchemy
- Marshmallow serialization
- Alembic database migrations
- SQLite database

## Tech Stack

- Python 3.8
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- Marshmallow
- SQLite
- Git & GitHub

## Project Structure

```text
flask-sqlalchemy-workout-api
│
├── README.md
├── Pipfile
├── .gitignore
│
└── server
    ├── app.py
    ├── models.py
    ├── schemas.py
    ├── seed.py
    └── migrations/
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd flask-sqlalchemy-workout-api
```

Install dependencies:

```bash
pipenv install
pipenv shell
```

Navigate to the server directory:

```bash
cd server
```

Run migrations:

```bash
python -m flask db upgrade
```

Seed the database:

```bash
python seed.py
```

Start the server:

```bash
python app.py
```

The API will run at:

```text
http://127.0.0.1:5555
```

## Database Models

### Exercise

| Field | Type |
|---------|---------|
| id | Integer |
| name | String |
| muscle_group | String |

### Workout

| Field | Type |
|---------|---------|
| id | Integer |
| date | String |
| duration | Integer |

### WorkoutExercise

| Field | Type |
|---------|---------|
| id | Integer |
| sets | Integer |
| reps | Integer |
| weight | Integer |
| workout_id | Foreign Key |
| exercise_id | Foreign Key |

## API Routes

### Home

```http
GET /
```

### Workouts

```http
GET /workouts
GET /workouts/<id>
```

### Exercises

```http
GET /exercises
GET /exercises/<id>
```

## Example Response

```json
{
  "id": 1,
  "date": "2026-06-18",
  "duration": 45,
  "workout_exercises": [
    {
      "sets": 3,
      "reps": 10,
      "weight": 135,
      "exercise": {
        "name": "Bench Press",
        "muscle_group": "Chest"
      }
    }
  ]
}
```

## Validation

WorkoutExercise validates:

- sets > 0
- reps > 0

## Seed Data

The project includes sample exercises:

- Bench Press
- Squat
- Deadlift
- Pull Up
- Overhead Press

## Future Enhancements

- POST /workouts
- POST /exercises
- PATCH /workouts/<id>
- DELETE /workouts/<id>
- Authentication
- User accounts
- Workout analytics

## Author

Steven Rouse
