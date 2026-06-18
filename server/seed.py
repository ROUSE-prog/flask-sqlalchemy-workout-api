from app import app
from models import db, Exercise, Workout, WorkoutExercise

with app.app_context():
    WorkoutExercise.query.delete()
    Exercise.query.delete()
    Workout.query.delete()

    bench = Exercise(name="Bench Press", muscle_group="Chest")
    squat = Exercise(name="Squat", muscle_group="Legs")
    deadlift = Exercise(name="Deadlift", muscle_group="Back")
    pull_up = Exercise(name="Pull Up", muscle_group="Back")
    press = Exercise(name="Overhead Press", muscle_group="Shoulders")

    workout_1 = Workout(date="2026-06-18", duration=45)
    workout_2 = Workout(date="2026-06-19", duration=60)

    db.session.add_all([bench, squat, deadlift, pull_up, press, workout_1, workout_2])
    db.session.commit()

    entries = [
        WorkoutExercise(workout_id=workout_1.id, exercise_id=bench.id, sets=3, reps=10, weight=135),
        WorkoutExercise(workout_id=workout_1.id, exercise_id=pull_up.id, sets=3, reps=8, weight=0),
        WorkoutExercise(workout_id=workout_2.id, exercise_id=squat.id, sets=4, reps=8, weight=185),
        WorkoutExercise(workout_id=workout_2.id, exercise_id=deadlift.id, sets=3, reps=5, weight=225),
        WorkoutExercise(workout_id=workout_2.id, exercise_id=press.id, sets=3, reps=10, weight=95),
    ]

    db.session.add_all(entries)
    db.session.commit()

    print("Database seeded successfully!")