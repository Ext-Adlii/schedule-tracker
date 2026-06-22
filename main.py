# UI Part for the schedule tracker system
# Import the schedule module that contains the business logic.
import schedule as schedule


def display_menu():
    # Show the main menu options.
    print("\nSchedule Tracker Menu:")
    print("1. Add Shift")
    print("2. View Schedule")
    print("3. Delete Shift")
    print("4. Calculate Total Hours")
    print("5. Exit")


def main():
    # Use a fixed filename for storing schedule data.
    filename = "database.json"

    # Load existing schedule data from the file, or start empty if the file is missing.
    schedule_data = schedule.load_schedule(filename)

    #While loop to keep the program running until the user decides to exit.
    while True:
        display_menu()
        choice = input("Enter your choice: ")

        if choice == '1':
            # Collect shift details from the user.
            date = input("Enter date (YYYY-MM-DD): ")
            start_time = input("Enter start time (HH:MM): ")
            end_time = input("Enter end time (HH:MM): ")

            # Add the new shift and save the updated schedule.
            schedule.add_shift(schedule_data, date, start_time, end_time)
            schedule.save_schedule(schedule_data, filename)

        elif choice == '2':
            # Display all saved shifts.
            schedule.view_schedule(schedule_data)

        elif choice == '3':
            # Get the shift details to delete.
            date = input("Enter date (YYYY-MM-DD): ")
            start_time = input("Enter start time: ")
            end_time = input("Enter end time: ")

            # Remove the shift and save the schedule.
            schedule.delete_shift(schedule_data, date, start_time, end_time)
            schedule.save_schedule(schedule_data, filename)

        elif choice == '4':
            # Calculate and print the total hours across all shifts.
            total_hours = schedule.calculate_total_hours(schedule_data)
            print(f"Total hours worked: {total_hours:.2f} hours")

        elif choice == '5':
            # Exit the program.
            print("Exiting Schedule Tracker. Goodbye!")
            break

        else:
            # Handle invalid menu choices.
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    # Run the main program only when this file is executed directly.
    main()