from marshmallow import Schema, fields


class ExerciseSchema(Schema):
    id = fields.Int()
    name = fields.Str()
    muscle_group = fields.Str()


class WorkoutExerciseSchema(Schema):
    id = fields.Int()
    sets = fields.Int()
    reps = fields.Int()
    weight = fields.Int()
    exercise = fields.Nested(ExerciseSchema)


class WorkoutSchema(Schema):
    id = fields.Int()
    date = fields.Str()
    duration = fields.Int()

    workout_exercises = fields.Nested(
        WorkoutExerciseSchema,
        many=True
    )