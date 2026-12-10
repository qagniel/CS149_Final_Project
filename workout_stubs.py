"""
A "set" is one dictionary, for example:
    {"date": "2026-11-09", "exercise": "Bench Press",
     "muscle_group": "chest", "weight_lbs": 185.0, "reps": 8}
"""


def load_workouts(path: str) -> list[dict]:
    """Read every set from the workout file.

    Arguments:
        path: Path to the CSV file

    Return:
        One dictionary per set. weight_lbs is a float and reps is an
        integer. Returns empty list if the file doesn't exist.
    """
    pass


def save_workouts(path: str, sets: list[dict]) -> None:
    """write every set back to the workout CSV, header row first.

    arguments:
        path: Path to the CSV file.
        sets: One dictionary per set.

    Returns:
        Nothing. The file is overwritten with the new sets.
    """
    pass


def add_set(sets: list[dict], date: str, exercise: str, muscle_group: str,
            weight_lbs: float, reps: int) -> list[dict]:
    """Add one new set to the list of logged sets.

    arguments:
        sets: The sets logged so far.
        date: Date of the set.
        exercise: Name of the exercise.
        muscle_group: Main muscle group
        weight_lbs: Weight lifted in pounds (0 for bodyweight).
        reps: Number of reps completed.

    Returns:
    The list of sets with the new set appended at the end.
    """
    pass


def is_valid_set(weight_lbs: float, reps: int) -> bool:
    """Check that a set's numbers are possible before it is logged.

    arguments:
        weight_lbs: Weight lifted in pounds (0 is allowed for bodyweight).
        reps: Number of reps completed.

    Returns:
        True if weight_lbs is at least 0 and reps is at least 1,
        otherwise False.
    """
    pass


def set_volume(one_set: dict) -> float:
    """Calc the volume of one set (weight times reps).

    Returns:
        weight_lbs multiplied by reps.
    """
    pass


def estimate_one_rep_max(weight_lbs: float, reps: int) -> float:
    """Estimate a one-rep max with the "Epley" formula.

    Epley formula = weight * (1 + reps / 30). One rep returns the same weight and
    0 reps returns 0.0

    Returns:
        The estimated one-rep max in pounds, rounded to one decimal place.
    """
    pass


def personal_records(sets: list[dict]) -> dict[str, float]:
    """Find the best estimated one-rep max for each exercise.

    arguments:
        sets: One dictionary per set.

    Returns:
        A dictionary mapping each exercise name to the highest
        estimated one-rep max among its sets. Returns an empty
        dictionary if no sets are logged.
    """
    pass


def volume_by_muscle_group(sets: list[dict]) -> dict[str, float]:
    """Add up the total volume (weight times reps) for each muscle group.

    arguments:
        sets: One dictionary per set.

    Returns:
        A dictionary mapping each muscle group to its total volume in
        pounds.
    """
    pass


def sets_in_range(sets: list[dict], start: str, end: str) -> list[dict]:
    """Keep only the sets whose date falls between start and end you set

    arguments:
        sets: One dictionary per set.
        start: First date to include as YYYY-MM-DD
        end: Last date to include as YYYY-MM-DD

    Returns:
        The sets from start through end, including both ends, in their
        original order.
    """
    pass


def history_by_exercise(sets: list[dict]) -> dict[str, list[dict]]:
    """Group sets by exercise to show progress over time.

    arguments:
        sets: One dictionary per set.

    Returns:
        A dictionary mapping each exercise name to a list of its sets,
        oldest first.
    """
    pass
