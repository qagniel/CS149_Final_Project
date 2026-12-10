"""Logic functions for the gym tracker.

A "set" is one dictionary, for example:
    {"date": "2026-11-09", "exercise": "Bench Press",
     "muscle_group": "chest", "weight_lbs": 185.0, "reps": 8}
"""

import csv

FIELDS = ["date", "exercise", "muscle_group", "weight_lbs", "reps"]


def load_workouts(path: str) -> list[dict]:
    """Read every set from the workout file."""
    sets = []
    try:
        with open(path, "r", newline="") as file:
            reader = csv.DictReader(file)
            for row in reader:
                one_set = {
                    "date": row["date"],
                    "exercise": row["exercise"],
                    "muscle_group": row["muscle_group"],
                    "weight_lbs": float(row["weight_lbs"]),
                    "reps": int(row["reps"]),
                }
                sets.append(one_set)
    except FileNotFoundError:
        return []
    return sets


def save_workouts(path: str, sets: list[dict]) -> None:
    """Write every set back to the workout CSV, header row first."""
    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for one_set in sets:
            writer.writerow(one_set)


def add_set(sets: list[dict], date: str, exercise: str, muscle_group: str,
            weight_lbs: float, reps: int) -> list[dict]:
    """Add one new set to the list of logged sets."""
    new_set = {
        "date": date,
        "exercise": exercise,
        "muscle_group": muscle_group,
        "weight_lbs": weight_lbs,
        "reps": reps,
    }
    sets.append(new_set)
    return sets


def is_valid_set(weight_lbs: float, reps: int) -> bool:
    """Check that a set's numbers are possible before it is logged."""
    return weight_lbs >= 0 and reps >= 1


def set_volume(one_set: dict) -> float:
    """Calc the volume of one set (weight times reps)."""
    return one_set["weight_lbs"] * one_set["reps"]


def estimate_one_rep_max(weight_lbs: float, reps: int) -> float:
    """Estimate a one-rep max with the "Epley" formula."""
    if reps <= 0:
        return 0.0
    if reps == 1:
        return float(weight_lbs)
    one_rep_max = weight_lbs * (1 + reps / 30)
    return round(one_rep_max, 1)


def personal_records(sets: list[dict]) -> dict[str, float]:
    """Find the best estimated one-rep max for each exercise."""
    records = {}
    for one_set in sets:
        name = one_set["exercise"]
        one_rep_max = estimate_one_rep_max(one_set["weight_lbs"], one_set["reps"])
        if name not in records or one_rep_max > records[name]:
            records[name] = one_rep_max
    return records


def volume_by_muscle_group(sets: list[dict]) -> dict[str, float]:
    """Add up the total volume (weight times reps) for each muscle group."""
    totals = {}
    for one_set in sets:
        group = one_set["muscle_group"]
        if group not in totals:
            totals[group] = 0.0
        totals[group] += set_volume(one_set)
    return totals


def sets_in_range(sets: list[dict], start: str, end: str) -> list[dict]:
    """Keep only the sets whose date falls between start and end."""
    result = []
    for one_set in sets:
        if start <= one_set["date"] <= end:
            result.append(one_set)
    return result


def get_date(one_set: dict) -> str:
    """Return the date of one set, used to sort sets by date."""
    return one_set["date"]


def history_by_exercise(sets: list[dict]) -> dict[str, list[dict]]:
    """Group sets by exercise to show progress over time."""
    history = {}
    for one_set in sets:
        name = one_set["exercise"]
        if name not in history:
            history[name] = []
        history[name].append(one_set)
    for exercise_sets in history.values():
        exercise_sets.sort(key=get_date)
    return history
