"""Gym Exercise Tracker: menus, prompts, and output.

All of the logic lives in workouts.py. This file only talks to the user.
"""

import datetime

from workouts import (load_workouts, save_workouts, add_set, is_valid_set,
                      estimate_one_rep_max, personal_records,
                      volume_by_muscle_group, sets_in_range,
                      history_by_exercise)

FILE_NAME = "workouts.csv"


def ask_text(prompt: str) -> str:
    """Ask until the user types something that is not blank."""
    while True:
        answer = input(prompt).strip()
        if answer != "":
            return answer
        print("This can't be blank.")


def ask_float(prompt: str) -> float:
    """Ask until the user types a number."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, like 185 or 62.5.")


def ask_int(prompt: str) -> int:
    """Ask until the user types a whole number."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number, like 8.")


def ask_date(prompt: str, default: str) -> str:
    """Ask for a YYYY-MM-DD date. Pressing Enter uses the default."""
    while True:
        answer = input(f"{prompt} [{default}]: ").strip()
        if answer == "":
            return default
        try:
            datetime.date.fromisoformat(answer)
            return answer
        except ValueError:
            print("Please use the format YYYY-MM-DD, like 2026-11-09.")


def show_sets(sets: list[dict]) -> None:
    """Print sets as a table with lined-up columns.
    Numbers and </> are to align text in their rows and columns, this was something
    I didn't learn until this project"""

    print(f"{'Date':<12}{'Exercise':<24}{'Weight':>8}{'Reps':>6}{'Est 1RM':>10}")
    print("-" * 60)
    for one_set in sets:
        one_rep_max = estimate_one_rep_max(one_set["weight_lbs"], one_set["reps"])
        print(f"{one_set['date']:<12}{one_set['exercise']:<24}"
              f"{one_set['weight_lbs']:>8.1f}{one_set['reps']:>6}"
              f"{one_rep_max:>10.1f}")


def log_a_set(sets: list[dict]) -> None:
    """Ask for one set, check it, add it, and save the file."""
    today = datetime.date.today().isoformat()
    date = ask_date("Date", today)
    exercise = ask_text("Exercise: ").title()
    muscle_group = ask_text("Muscle group: ").lower()
    weight_lbs = ask_float("Weight in lbs (0 for bodyweight): ")
    reps = ask_int("Reps: ")

    if not is_valid_set(weight_lbs, reps):
        print("That set was not saved. Weight must be 0 or more and reps must be 1 or more.")
        return

    add_set(sets, date, exercise, muscle_group, weight_lbs, reps)
    save_workouts(FILE_NAME, sets)
    print(f"Saved: {exercise}, {weight_lbs:.1f} lbs x {reps}.")


def show_personal_records(sets: list[dict]) -> None:
    """Print the best estimated one-rep max for each exercise."""
    records = personal_records(sets)
    if len(records) == 0:
        print("No sets logged yet.")
        return
    print(f"{'Exercise':<24}{'Best Est 1RM':>14}")
    print("-" * 38)
    for exercise, best in sorted(records.items()):
        print(f"{exercise:<24}{best:>14.1f}")


def show_volume(sets: list[dict]) -> None:
    """Ask for a date range and print the volume for each muscle group."""
    today = datetime.date.today()
    week_ago = today - datetime.timedelta(days=6)
    start = ask_date("Start date", week_ago.isoformat())
    end = ask_date("End date", today.isoformat())
    if start > end:
        print("The start date must come before the end date.")
        return

    totals = volume_by_muscle_group(sets_in_range(sets, start, end))
    if len(totals) == 0:
        print(f"No sets logged from {start} to {end}.")
        return
    print(f"Volume from {start} to {end}")
    print(f"{'Muscle group':<18}{'Volume (lbs)':>14}")
    print("-" * 32)
    for group, total in sorted(totals.items()):
        print(f"{group:<18}{total:>14,.1f}")


def show_history(sets: list[dict]) -> None:
    """Ask for an exercise and print its sets, oldest first."""
    history = history_by_exercise(sets)
    if len(history) == 0:
        print("No sets logged yet.")
        return

    print("Exercises logged:")
    for exercise in sorted(history):
        print(f"  {exercise}")
    exercise = ask_text("Which exercise? ").title()

    if exercise not in history:
        print(f"No sets found for {exercise}.")
        return
    show_sets(history[exercise])


def main() -> None:
    """Run the menu until the user chooses to quit."""
    sets = load_workouts(FILE_NAME)
    print(f"Gym Exercise Tracker: {len(sets)} sets loaded.")

    while True:
        print()
        print("1) Log a set")
        print("2) Personal records")
        print("3) Volume by muscle group")
        print("4) Exercise history")
        print("5) Quit")
        choice = input("Choose 1-5: ").strip()

        if choice == "1":
            log_a_set(sets)
        elif choice == "2":
            show_personal_records(sets)
        elif choice == "3":
            show_volume(sets)
        elif choice == "4":
            show_history(sets)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


if __name__ == "__main__":
    main()
