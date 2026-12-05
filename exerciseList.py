"""Reference lists of Strong exercise names used by exercise_map.csv.

strong_exercises comes from PeFerreira98/Jefit2Strong.csv.converter (exerciseList.py).
Map rows with confidence "high" or "medium" must target one of these names.

strong_extra_exercises are well-known Strong library names outside that list.
Map rows with confidence "outside-list" must target one of these. They are less
certain: check them in the pilot import.
"""

strong_exercises = ['Back Extension', 'Back Extension (Machine)', 'Bench Dip', 'Bench Press (Barbell)', 'Bench Press (Dumbbell)', 'Bent Over One Arm Row (Dumbbell)', 'Bent Over Row (Barbell)', 'Bicep Curl (Barbell)', 'Bicep Curl (Dumbbell)', 'Bicep Curl (Machine)', 'Cable Crossover', 'Calf Press on Leg Press', 'Calf Press on Seated Leg Press', 'Chest Fly', 'Chest Fly (Dumbbell)', 'Chest Press (Machine)', 'Chest Raise (cable) ', 'Cross Body Crunch', 'Crunch', 'Crunch (Machine)', 'Cycling (Indoor)', 'Deadlift (Barbell)', 'Decline Bench Press (Dumbbell)', 'Decline Crunch', 'Down Cable Crossover', 'Face Pull (Cable)', 'Flat Leg Raise', 'Front Raise (Barbell)', 'Front Raise (Dumbbell)', 'Hammer Curl (Cable)', 'Hammer Curl (Dumbbell)', 'Hip Abductor (Machine)', 'Hip Adductor (Machine)', 'Hip Thrust (Barbell)', 'Hip Thrust (Bodyweight)', 'Incline Bench Press (Barbell)', 'Incline Bench Press (Cable)', 'Incline Bench Press (Dumbbell)', 'Incline Chest Fly (Dumbbell)', 'Incline Row (Dumbbell)', 'Lat Pulldown (Cable)', 'Lat Pulldown (Machine)', 'Lat Pulldown (Single Arm)', 'Lateral Raise (Dumbbell)', 'Leg Extension (Machine)', 'Leg Press', 'Lunge (Dumbbell)', 'Overhead Press (Dumbbell)', 'Plank', 'Preacher Curl (Barbell)', 'Reverse Fly (Cable)', 'Reverse Fly (Dumbbell)', 'Reverse Fly (Machine)', 'Running (Treadmill)', 'Seated Leg Curl (Machine)', 'Seated Overhead Press (Barbell)', 'Seated Row (Cable)', 'Seated Row (Machine)', 'Shoulder Press (Machine)', 'Sit Up', 'Skullcrusher (Barbell)', 'Skullcrusher (Dumbbell)', 'Squat (Barbell)', 'Squat (Smith Machine)', 'Standing Calf Raise (Dumbbell)', 'Standing Calf Raise (Smith Machine)', 'Sumo Deadlift (Barbell)', 'T Bar Row', 'Thruster (Barbell)', 'Triceps Extension (Barbell)', 'Triceps Extension (Dumbbell)', 'Triceps Pushdown (Cable - Straight Bar)', 'Upper Cable Crossover', 'Upright Row (Barbell)', 'Weighted Russian Twist']

strong_extra_exercises = ['Cable Crunch', 'Concentration Curl (Dumbbell)', 'Deadlift (Dumbbell)', 'Elliptical Machine', 'Glute Kickback (Machine)', 'Goblet Squat (Kettlebell)', 'Hack Squat', 'Incline Curl (Dumbbell)', 'Lateral Raise (Cable)', 'Lateral Raise (Machine)', 'Lunge (Bodyweight)', 'Lying Leg Curl (Machine)', 'Overhead Press (Barbell)', 'Overhead Press (Smith Machine)', 'Preacher Curl (Dumbbell)', 'Preacher Curl (Machine)', 'Rowing (Machine)', 'Seated Calf Raise (Machine)', 'Shrug (Dumbbell)', 'Squat (Dumbbell)', 'Torso Rotation (Machine)', 'Triceps Extension (Cable)', 'Walking']

# Hevy library names. Map rows with confidence "hevy" must target one of these.
# Sources: Hevy app (equipment filter "Suspension"), Hevy exercise search, and the
# diagnostic import of 2026-12-05 (T7, T8: imported as library exercises, not custom).
hevy_exercises = ['Bicep Curl (Suspension)', 'Chest Fly (Suspension)', 'Dumbbell Step Up', 'Front Raise (Suspension)', 'Glute Bridge', 'Jack Knife (Suspension)', 'Low Row (Suspension)', 'Reverse Plank', 'Squat (Suspension)', 'Triceps Dip (Assisted)', 'Triceps Extension (Suspension)']

# Strong names Hevy recognised and renamed to its own on import (verified: Hevy export of the
# 2026-12-01 import, compared with tools/compare_hevy.py). Strong name -> Hevy name.
hevy_renames = {
    'Bent Over One Arm Row (Dumbbell)': 'Dumbbell Row',
    'Chest Fly': 'Chest Fly (Machine)',
    'Concentration Curl (Dumbbell)': 'Concentration Curl',
    'Cycling (Indoor)': 'Spinning',
    'Elliptical Machine': 'Elliptical Trainer',
    'Face Pull (Cable)': 'Face Pull',
    'Goblet Squat (Kettlebell)': 'Kettlebell Goblet Squat',
    'Hack Squat': 'Hack Squat (Machine)',
    'Hip Abductor (Machine)': 'Hip Abduction (Machine)',
    'Hip Adductor (Machine)': 'Hip Adduction (Machine)',
    'Incline Curl (Dumbbell)': 'Seated Incline Curl (Dumbbell)',
    'Incline Row (Dumbbell)': 'Chest Supported Incline Row (Dumbbell)',
    'Leg Press': 'Leg Press (Machine)',
    'Lunge (Bodyweight)': 'Lunge',
    'Rowing (Machine)': 'Rowing Machine',
    'Running (Treadmill)': 'Treadmill',
    'Seated Calf Raise (Machine)': 'Seated Calf Raise',
    'Seated Row (Cable)': 'Seated Cable Row - V Grip (Cable)',
    'Shoulder Press (Machine)': 'Seated Shoulder Press (Machine)',
    'Torso Rotation (Machine)': 'Torso Rotation',
    'Triceps Pushdown (Cable - Straight Bar)': 'Triceps Pushdown',
}


def list_strong_exercises(strong_filename):
    """Print the distinct exercise names of a Strong CSV export."""
    import csv
    with open(strong_filename, newline='', encoding='utf-8') as strong_csv:
        names = sorted({row['Exercise Name'] for row in csv.DictReader(strong_csv)})
    print(names)
    return names


def list_motra_exercises(motra_filename):
    """Print the distinct exercise names of a Motra .xlsx export."""
    from converter import parse_motra
    names = sorted({s.exercise for w in parse_motra(motra_filename) for s in w.sets}, key=str.lower)
    print(names)
    return names
