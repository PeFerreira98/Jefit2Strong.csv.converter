# Motra-to-Strong.csv-converter

Converts a workout export from the **Motra** app (`.xlsx`) into a **Strong**-format CSV, so the history can be imported into **Hevy** (or other apps that read Strong exports, such as FitNotes and Liftin').

Motra shuts down on 2027-03-31. Export your data before then and keep the original `.xlsx` as your archive. This converter does not change it.

Based on [PeFerreira98/Jefit2Strong.csv.converter](https://github.com/PeFerreira98/Jefit2Strong.csv.converter).

## Setup

You need Python 3.10 or newer and one library, `openpyxl`. Pick one of these:

```sh
# Option A: uv (no install step; uv reads the dependency from the script header)
uv run converter.py --help

# Option B: a virtual environment
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python converter.py --help
```

The examples below use `uv run`. With option B, replace it with `.venv/bin/python`.

## Get the Motra export

Request the export in Motra ([Motra help: data import and export](https://help.motra.com/en/articles/10057923-data-import-and-export)) and save it in `motra-source/`. That folder, `output/` and all `.xlsx` files are git-ignored, so your personal data is never committed.

## Workflow

### 1. See what is in the file

```sh
uv run converter.py motra-source/Motra_Workouts_Export_2026-12-01.xlsx --list
```

```
   #         rows  start                sets      dur  title
   1         1-38  2026-04-18 15:30:00    26       1h  Saturday Afternoon Workout
   2        39-62  2026-04-19 18:45:00    12       1h  Sunday Evening Workout
 ...
```

`rows` are the Excel row numbers of each workout block, as shown when you open the `.xlsx` in Excel or Numbers.

### 2. Review the exercise names

```sh
uv run converter.py motra-source/Motra_Workouts_Export_2026-12-01.xlsx --list-exercises
```

Motra writes the equipment first ("Dumbbell Lateral Raise"). Strong writes it last ("Lateral Raise (Dumbbell)"). [`exercise_map.csv`](exercise_map.csv) translates the names and is meant to be edited by you:

| column | meaning |
|---|---|
| `motra_name` | the name in the Motra export |
| `strong_name` | the Strong name to write (empty = keep the Motra name) |
| `confidence` | `high` or `medium`: target is in the reference list `strong_exercises` ([exerciseList.py](exerciseList.py)) · `outside-list`: a well-known Strong name outside that list (`strong_extra_exercises`), so check it in the pilot · `hevy`: a name from Hevy's own library (`hevy_exercises`, e.g. `Low Row (Suspension)`) · `keep`: use the Motra name as is |
| `note` | why |

Names that are kept become **custom exercises** in Hevy. Six Suspension Trainer exercises map to Hevy's `(Suspension)` exercises. The other TRX / Suspension Trainer exercises have no Hevy equivalent and are kept. A wrong match quietly merges two exercises into one progress chart, so when in doubt, keep.

If a newer Motra export contains new exercise names, add them to the map with:

```sh
uv run converter.py motra-source/<new export>.xlsx --init-map --force
```

Existing rows are kept, and new names are added with `confidence=review` for you to fill in.

### 3. Pilot with a few workouts

Pick a strength, a TRX and a cardio workout from `--list` and pass any row inside each one. A workout is always converted whole:

```sh
uv run converter.py motra-source/Motra_Workouts_Export_2026-12-01.xlsx \
    --rows 1,122,308 -o output/pilot.csv
```

`--rows` takes single rows and ranges, comma-separated: `--rows 1-62,2756-2800`.

### 4. Import the pilot into Hevy and check it

In Hevy: **Profile > Settings > Export & Import Data > Import Data > Import Strong CSV**, then select `output/pilot.csv`.

Hevy allows **only one import**, but an import can be reverted. To test, import, check, revert, then import the next version. Do the final import only when you are ready to switch completely.

Check:
- exercise names (mapped ones joined Hevy's library, kept ones became custom exercises)
- durations of workouts over one hour (written as `1h 15m`)
- cardio time (Elliptical, Treadmill) and distance (written in km)
- Machine Assisted Dip (Motra stores the assist as negative weight, e.g. `-25`)
- Workout Notes (summary of Motra's Effort, calories, TVL and heart-rate zones)

If something is wrong, adjust `exercise_map.csv` or the options, and revert the pilot import in Hevy before importing again.

### 5. Convert everything

```sh
uv run converter.py motra-source/Motra_Workouts_Export_2026-12-01.xlsx -o output/strong_workouts.csv
```

After writing, the converter prints a check:

```
  skipped 56 workouts with no sets (rows 110, 1200, ...)
  set counts: 167 of 167 workouts match Motra's Total Sets
  volume (info only): 94 of 167 workouts equal Motra TVL; Motra counts dumbbells per hand
  exercise names: 74 mapped to Strong names, 53 kept
  111 workouts, 1417 sets written
```

- **Workouts with no sets** are Apple Watch activities Motra recorded (walks, pickleball, "Functional Strength" with no sets logged). A Strong CSV has one row per set, so they cannot be included. They remain in Apple Health.
- **Volume** differs from Motra's TVL because Motra counts dumbbell exercises per hand and treats assisted weight differently. This is expected. `--verbose` lists the differences.

## Options

| option | effect |
|---|---|
| `-o, --output FILE` | output CSV (default `output/strong_workouts.csv`) |
| `--rows RANGES` | only workouts touching these Excel rows, e.g. `1-38,122` |
| `--list` | list workouts with row spans, then exit |
| `--list-exercises` | list Motra exercise names, set counts and mapping, then exit |
| `--map FILE` | exercise map (default `exercise_map.csv`) |
| `--init-map [--force]` | write the map from the workbook names, then exit |
| `--keep-motra-names` | ignore the map and keep all Motra names |
| `--strict` | fail if an exercise name is missing from the map |
| `--distance-unit km\|m` | unit of the Distance column (default `km`) |
| `--no-workout-notes` | leave Workout Notes empty |
| `-v, --verbose` | list per-workout volume differences |

## Column mapping

| Strong column | from Motra |
|---|---|
| Date | Workout Start |
| Workout Name | workout title |
| Duration | Total Duration (seconds), as `45m` / `1h 15m` |
| Exercise Name | Exercise, translated by `exercise_map.csv` |
| Set Order | counted per exercise within each workout |
| Weight | Weight (kgs), kept in kg (set Hevy to kg before importing) |
| Reps | Reps |
| Distance | Distance (m), converted to km |
| Seconds | Time (seconds) |
| Notes | Note |
| Workout Notes | `Motra: Effort 6/10 · 458 kcal · TVL 6830 kg · HR Z1 35m 11s, …` |
| RPE | empty (Motra's Effort is per workout, not per set) |

Not carried over: Rest Time, Primary Muscle Groups and Workout End (Start plus Duration). Your original `.xlsx` keeps them.

## Known limits

- Hevy officially supports only CSV files exported by the Strong app itself. This file follows the layout of a real Strong export, but test with the pilot first.
- The duration format for workouts over an hour, the distance unit and negative (assisted) weight are not documented by Strong or Hevy. Step 4 verifies them.
- The `outside-list` names in `exercise_map.csv` are believed to be standard Strong names but are not confirmed. If one shows up as a custom exercise in Hevy, change it or set it to `keep`.

## Files

- [converter.py](converter.py): the converter
- [exercise_map.csv](exercise_map.csv): Motra → Strong exercise names (edit this)
- [exerciseList.py](exerciseList.py): the reference lists of Strong names
- [plans/motra-to-strong-conversion-notes.md](plans/motra-to-strong-conversion-notes.md): background and analysis
