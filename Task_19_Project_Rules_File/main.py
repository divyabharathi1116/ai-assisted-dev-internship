"""Command-line interface for the Student Task Manager."""

from task_manager import (
    add_task,
    complete_task,
    format_tasks,
    get_all_tasks,
    search_tasks,
)


def print_menu():
    """Display the Student Task Manager menu."""
    print("\n=== Student Task Manager ===")
    print("1. Add a student task")
    print("2. Display all tasks")
    print("3. Mark a task as completed")
    print("4. Search tasks by name")
    print("5. Exit")


def main():
    """Run the interactive Student Task Manager CLI loop."""
    tasks = []

    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            title = input("Enter task name: ")
            try:
                created = add_task(tasks, title)
                print(f"Added task #{created['id']}: {created['title']}")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "2":
            print("\n--- All Tasks ---")
            print(format_tasks(get_all_tasks(tasks)))
        elif choice == "3":
            raw_id = input("Enter task ID to mark completed: ").strip()
            try:
                task_id = int(raw_id)
                updated = complete_task(tasks, task_id)
                print(f"Marked task #{updated['id']} as completed: {updated['title']}")
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "4":
            query = input("Enter search keyword: ")
            try:
                matches = search_tasks(tasks, query)
                print("\n--- Search Results ---")
                print(
                    format_tasks(
                        matches,
                        empty_message="No matching tasks found.",
                    )
                )
            except ValueError as err:
                print(f"Error: {err}")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1 to 5.")


if __name__ == "__main__":
    main()
