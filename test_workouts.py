"""pytest tests for the logic functions in workouts.py."""

from workouts import (
    add_set,
    estimate_one_rep_max,
    get_date,
    history_by_exercise,
    is_valid_set,
    load_workouts,
    personal_records,
    save_workouts,
    set_volume,
    sets_in_range,
    volume_by_muscle_group,
)


def make_set(date, exercise, muscle_group, weight_lbs, reps):
    """Build a dictionary for a set."""
    return {"date": date, "exercise": exercise, "muscle_group": muscle_group,
            "weight_lbs": weight_lbs, "reps": reps}


SAMPLE = [
    make_set("2026-11-09", "Bench Press", "chest", 185.0, 8),
    make_set("2026-11-02", "Bench Press", "chest", 175.0, 8),
    make_set("2026-11-05", "Squat", "legs", 225.0, 5),
    make_set("2026-11-12", "Pull Up", "back", 0.0, 10),
]


def test_load_workouts(tmp_path):
    """Load sets from a CSV and return [] for a missing file."""
    path = tmp_path / "workouts.csv"
    path.write_text("date,exercise,muscle_group,weight_lbs,reps\n"
                    "2026-11-09,Bench Press,chest,185,8\n")
    sets = load_workouts(str(path))
    assert sets == [make_set("2026-11-09", "Bench Press", "chest", 185.0, 8)]
    # Numbers come back as numbers, not strings
    assert isinstance(sets[0]["weight_lbs"], float)
    assert isinstance(sets[0]["reps"], int)
    # A missing file is not an error, just no sets yet
    assert load_workouts(str(tmp_path / "missing.csv")) == []


def test_save_workouts(tmp_path):
    """Saved sets load back the same, and saving overwrites."""
    path = str(tmp_path / "workouts.csv")
    save_workouts(path, SAMPLE)
    assert load_workouts(path) == SAMPLE  # round trip keeps every set
    save_workouts(path, [])
    assert load_workouts(path) == []  # saving overwrites, it doesn't append


def test_add_set():
    """New sets are appended to the end of the list."""
    sets = []
    result = add_set(sets, "2026-11-09", "Bench Press", "chest", 185.0, 8)
    assert result == [make_set("2026-11-09", "Bench Press", "chest", 185.0, 8)]
    add_set(sets, "2026-11-10", "Squat", "legs", 225.0, 5)
    assert len(sets) == 2
    assert sets[-1]["exercise"] == "Squat"  # new sets go on the end


def test_is_valid_set():
    """Accept real sets and reject negative weight or too few reps."""
    assert is_valid_set(185.0, 8)
    assert is_valid_set(0.0, 10)  # bodyweight
    assert is_valid_set(135.0, 1)  # edge: exactly one rep
    assert not is_valid_set(-5.0, 8)
    assert not is_valid_set(185.0, 0)
    assert not is_valid_set(185.0, -3)


def test_set_volume():
    """Volume is weight times reps."""
    assert set_volume(SAMPLE[0]) == 1480.0  # 185 x 8
    assert set_volume(SAMPLE[3]) == 0.0  # bodyweight counts as 0


def test_estimate_one_rep_max():
    """Check the Epley formula and the 1-rep and 0-rep cases."""
    assert estimate_one_rep_max(185.0, 8) == 234.3  # 185 * (1 + 8/30)
    assert estimate_one_rep_max(225.0, 5) == 262.5
    assert estimate_one_rep_max(200.0, 1) == 200.0  # one rep is the max itself
    assert estimate_one_rep_max(200.0, 0) == 0.0
    assert estimate_one_rep_max(200.0, -2) == 0.0


def test_personal_records():
    """Keep the best estimated one-rep max for each exercise."""
    records = personal_records(SAMPLE)
    assert records == {"Bench Press": 234.3, "Squat": 262.5, "Pull Up": 0.0}
    assert personal_records([]) == {}
    # Lighter weight for more reps can beat heavier weight for fewer reps
    sets = [make_set("2026-11-01", "Deadlift", "back", 315.0, 1),
            make_set("2026-11-08", "Deadlift", "back", 275.0, 6)]
    assert personal_records(sets) == {"Deadlift": 330.0}


def test_volume_by_muscle_group():
    """Add up volume for each muscle group."""
    totals = volume_by_muscle_group(SAMPLE)
    assert totals == {"chest": 1480.0 + 1400.0, "legs": 1125.0, "back": 0.0}
    assert volume_by_muscle_group([]) == {}


def test_sets_in_range():
    """Keep sets between two dates, including both ends."""
    result = sets_in_range(SAMPLE, "2026-11-05", "2026-11-09")
    assert result == [SAMPLE[0], SAMPLE[2]]  # both ends included, order kept
    assert sets_in_range(SAMPLE, "2026-12-01", "2026-12-31") == []
    # Dates in different months still compare correctly as strings
    assert sets_in_range(SAMPLE, "2026-10-30", "2026-11-02") == [SAMPLE[1]]


def test_history_by_exercise():
    """Group sets by exercise, oldest first."""
    history = history_by_exercise(SAMPLE)
    assert sorted(history) == ["Bench Press", "Pull Up", "Squat"]
    bench_dates = [s["date"] for s in history["Bench Press"]]
    assert bench_dates == ["2026-11-02", "2026-11-09"]  # oldest first
    assert history_by_exercise([]) == {}


def test_get_date():
    """Return the date string of a set."""
    assert get_date(SAMPLE[0]) == "2026-11-09"
