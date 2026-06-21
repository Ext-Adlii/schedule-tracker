#Welcome to FamilyMart Schedule System
#This system is designed to help you manage your work schedule efficiently.
#You can add, view, and delete your work shifts with ease.
#Handle business logic for the schedule tracker system

from datetime import datetime
import json

def add_shift(schedule, date, start_time, end_time):
    """Add a shift to the schedule."""
    # Create a list for this date if it does not exist yet.
    if date not in schedule:
        schedule[date] = []
    # Store the shift as a tuple so start and end stay paired.
    schedule[date].append((start_time, end_time))
    # Confirm the added shift to the user.
    print(f"Shift added: {date} {start_time} - {end_time}")

def view_schedule(schedule):
    """View the current schedule."""
    # Print each date and its shift times.
    if not schedule:
        print("No shifts scheduled.")
        return
    for date, shifts in schedule.items():
        for start_time, end_time in shifts:
            print(f"{date} {start_time} - {end_time}")

def delete_shift(schedule, date, start_time, end_time):
    """Delete a shift from the schedule."""
    # Remove the specified shift if the date exists.
    if date in schedule:
        try:
            # Shift entries are stored as tuples, so remove the exact tuple.
            schedule[date].remove((start_time, end_time))
            print(f"Shift deleted: {date} {start_time} - {end_time}")
            if not schedule[date]:
                del schedule[date]
        except ValueError:
            # Use try/except because remove() raises ValueError when the tuple is missing.
            print("Shift not found.")
    else:
        print("Date not found in schedule.")


def save_schedule(schedule, filename):
    # Save the schedule to a JSON file with readable formatting.
    with open(filename, "w") as file:
        json.dump(schedule, file, indent=4)


def load_schedule(filename):
    """Load the schedule from a JSON file."""
    # Return an empty schedule if the file is missing or invalid.
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            # JSON stores shift pairs as lists, so convert each one back to a tuple.
            # We use tuples because remove() later matches exact tuple values.
            return {date: [tuple(shift) for shift in shifts] for date, shifts in data.items()}
    except (FileNotFoundError, json.JSONDecodeError):
        # If the file is not found or is invalid JSON, start with an empty schedule.
        return {}


def get_all_shifts(schedule):
    """Get a list of all shifts in the schedule."""
    # Collect every shift into a list of tuples.
    all_shifts = []
    for date, shifts in schedule.items():
        for start_time, end_time in shifts:
            all_shifts.append((date, start_time, end_time))
    return all_shifts

def calculate_total_hours(schedule):
    total_hours = 0

    for date, shifts in schedule.items():
        for start_time, end_time in shifts:
            start = datetime.strptime(start_time, "%H:%M")
            end = datetime.strptime(end_time, "%H:%M")

            if end < start:
                end = end.replace(day=2)  # handle overnight

            total_hours += (end - start).seconds / 3600

    return total_hours