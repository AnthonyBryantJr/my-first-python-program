def show_tasks(tasks):
    print("\n--- To-Do List ---")
    for task_number, task in enumerate(tasks, start=1):
        print(f"{task_number}. {task}")
    if not tasks:
        print("No tasks remaining.")
    print(f"Total tasks remaining: {len(tasks)}")


def main():
    tasks = ["Buy groceries", "Do laundry", "Reply to emails"]
    show_tasks(tasks)

    while True:
        choice = input("\n[A]dd, [R]emove, or [Q]uit: ").strip().lower()

        if choice == "a":
            task = input("New task: ").strip()
            if not task:
                print("Enter a task with at least one character.")
                continue
            tasks.append(task)
        elif choice == "r":
            try:
                task_number = int(input("Task number to remove: "))
                # Check the displayed number before converting to a list index.
                # This also prevents zero or negative input from removing a task.
                if not 1 <= task_number <= len(tasks):
                    raise IndexError
                removed_task = tasks.pop(task_number - 1)
            except (ValueError, IndexError):
                print("Invalid task number. Choose a number from the list.")
                continue
            print(f"Removed: {removed_task}")
        elif choice == "q":
            break
        else:
            print("Choose A to add, R to remove, or Q to quit.")
            continue

        # Refresh the numbering and count after each successful change.
        show_tasks(tasks)


if __name__ == "__main__":
    main()
