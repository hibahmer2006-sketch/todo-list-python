tasks = []

def add_a_task():
    task = input("Enter a task: ").strip()
    if not task:
        print("No task entered.")
        return
    tasks.append(task)
    print("Task added!")

def view_tasks():
    if not tasks:
        print("No tasks yet.")
        return
    for i, item in enumerate(tasks, start=1):
        print(f"{i}. {item}")

def mark_done_or_remove():
    if not tasks:
        print("No tasks to remove.")
        return
    view_tasks()
    choice = input("Enter task number to remove (or 'c' to cancel): ").strip().lower()
    if choice == 'c':
        print("Canceled.")
        return
    try:
        idx = int(choice) - 1
        if idx < 0 or idx >= len(tasks):
            print("Invalid task number.")
            return
        removed = tasks.pop(idx)
        print(f"Removed: {removed}")
    except ValueError:
        print("Please enter a valid number.")

def menu():
    print()
    print('-' * 40)
    print()
    print("1. Add a task")
    print("2. View tasks")
    print("3. Mark a task as done or remove it")
    print("4. Exit")

def main():
    while True:
        menu()
        user_action = input("Choose option (1-4) or type command: ").strip().lower()
        if user_action in ("1", "add", "add a task"):
            add_a_task()
        elif user_action in ("2", "view", "view tasks"):
            view_tasks()
        elif user_action in ("3", "mark", "remove", "mark a task as done or remove it"):
            mark_done_or_remove()
        elif user_action in ("4", "exit", "quit"):
            print("Goodbye!")
            break
        else:
            print("That is not a valid action. Try '1', '2', '3', or '4'.")

if __name__ == "__main__":
    main()