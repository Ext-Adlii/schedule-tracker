# Schedule Tracker

This project is a simple schedule tracker for managing work shifts by date. It stores shifts in a JSON file and lets the user add, view, delete, and calculate total hours worked.

## Files

- `main.py` - User interface and program entry point.
- `schedule.py` - Business logic for adding, viewing, deleting, saving, loading, and calculating shifts.
- `database.json` - Data storage file for saved schedule entries.

## How it works

1. `main.py` starts the program and loads saved schedule data from `database.json`.
2. The user selects actions from a menu:
   - Add Shift
   - View Schedule
   - Delete Shift
   - Calculate Total Hours
3. The schedule data is stored in a dictionary where each key is a date string (`YYYY-MM-DD`) and each value is a list of shift tuples.
4. Shifts are saved back to `database.json` so they persist between runs.

## Why `try` and `except` are used

The code uses `try` and `except` to handle cases where an operation may fail, but the program should continue running safely.

### `load_schedule` with `try` / `except`

In `schedule.py`, `load_schedule(filename)` does this:

- `try` to open `database.json` and parse its JSON content.
- If the file does not exist, Python raises `FileNotFoundError`.
- If the file contains invalid JSON, Python raises `json.JSONDecodeError`.
- In either case, the function catches the exception and returns an empty schedule (`{}`) instead of crashing.

This is important because the program should still work when the data file is missing or damaged.

### `delete_shift` with `try` / `except ValueError`

In `schedule.py`, `delete_shift(schedule, date, start_time, end_time)` does this:

- Checks if the requested date exists in the schedule.
- Calls `schedule[date].remove((start_time, end_time))` to delete the exact shift tuple.
- `remove()` raises `ValueError` when the specified tuple is not found.
- The code catches `ValueError` and prints `"Shift not found."` instead of crashing.

This is especially useful because the user may enter a date or shift time that does not match any saved shift.

## Why tuples are used for shifts

In the schedule structure, each shift is stored as a tuple:

```python
(start_time, end_time)
```

This keeps the start time and end time together in a fixed pair. When removing a shift, the program can compare the full pair exactly, which is why `schedule[date].remove((start_time, end_time))` is used.

## Why `%H:%M` is used for time parsing

`calculate_total_hours` uses:

```python
start = datetime.strptime(start_time, "%H:%M")
end = datetime.strptime(end_time, "%H:%M")
```

The format string `%H:%M` means:

- `%H` - hour in 24-hour format (00-23)
- `%M` - minutes (00-59)

This ensures times like `09:00`, `15:30`, and `23:45` are parsed consistently.

If the end time is earlier than the start time, the code assumes the shift goes overnight and adjusts the end time to the next day.

## Running the project

1. Open a terminal in the `schedule_tracker` folder.
2. Run:

```bash
python main.py
```

3. Use the menu to add, view, delete, or calculate total hours.

## Summary

This project is a small Python schedule manager with a focus on safe data loading and clear error handling. The `try` / `except` blocks prevent crashes and make the program more user-friendly when input or file data is missing or incorrect.