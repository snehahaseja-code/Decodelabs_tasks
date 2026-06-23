# ================================================================
#   To-Do LIST — DecodeLabs Industrial Training
#   Project 1 | Batch 2026
#   Author  : Sneha Haseja
#   Concept : Accumulator Pattern + Defensive Coding (IPO Model)
# ================================================================

import textwrap


my_tasks = []
_next_id = 1


def add_task(description: str) -> None:
    global _next_id

    description = description.strip()

    if not description:
        print("\n  Task cannot be empty.\n")
        return

    task_record = {
        "id": _next_id,
        "task": description,
        "completed": False
    }

    my_tasks.append(task_record)
    _next_id += 1

    print(f"\n  Task #{task_record['id']} added successfully!\n")


def view_tasks() -> None:
    if not my_tasks:
        print("\n  Your to-do list is empty. Start adding tasks!\n")
        return

    ID_WIDTH = 5
    TASK_WIDTH = 45
    STATUS_WIDTH = 15

    print("\n" + "─" * (ID_WIDTH + TASK_WIDTH + STATUS_WIDTH + 4))
    print(f"{'ID':<{ID_WIDTH}} {'TASK':<{TASK_WIDTH}} {'STATUS':<{STATUS_WIDTH}}")
    print("─" * (ID_WIDTH + TASK_WIDTH + STATUS_WIDTH + 4))

    for task in my_tasks:
        status = "✓ Completed" if task["completed"] else "✗ Pending"

        wrapped_task = textwrap.wrap(task["task"], width=TASK_WIDTH)

        print(f"{task['id']:<{ID_WIDTH}} {wrapped_task[0]:<{TASK_WIDTH}} {status:<{STATUS_WIDTH}}")

        for line in wrapped_task[1:]:
            print(f"{'':<{ID_WIDTH}} {line:<{TASK_WIDTH}} {'':<{STATUS_WIDTH}}")

    print("─" * (ID_WIDTH + TASK_WIDTH + STATUS_WIDTH + 4))
    print(f"Total Tasks: {len(my_tasks)}\n")


def edit_task(task_id: int, new_description: str) -> None:
    new_description = new_description.strip()

    if not new_description:
        print("\n  Task description cannot be empty.\n")
        return

    for task in my_tasks:
        if task["id"] == task_id:
            task["task"] = new_description
            print(f"\n  Task #{task_id} updated successfully!\n")
            return

    print(f"\n  Task #{task_id} not found.\n")


def delete_task(task_id: int) -> None:
    for task in my_tasks:
        if task["id"] == task_id:
            my_tasks.remove(task)
            print(f"\n  Task #{task_id} deleted successfully!\n")
            return

    print(f"\n  Task #{task_id} not found.\n")


def mark_task_completed(task_id: int) -> None:
    for task in my_tasks:
        if task["id"] == task_id:

            if task["completed"]:
                print(f"\n  Task #{task_id} is already completed.\n")
                return

            task["completed"] = True
            print(f"\n  Task #{task_id} marked as completed!\n")
            return

    print(f"\n  Task #{task_id} not found.\n")


def show_menu() -> None:
    print("╔══════════════════════════════════════╗")
    print("║         DecodeLabs To-Do App         ║")
    print("╠══════════════════════════════════════╣")
    print("║  1 → Add a Task                      ║")
    print("║  2 → View All Tasks                  ║")
    print("║  3 → Edit a Task                     ║")
    print("║  4 → Delete a Task                   ║")
    print("║  5 → Mark Task as Completed          ║")
    print("║  6 → Exit                            ║")
    print("╚══════════════════════════════════════╝")


def main() -> None:
    print("\n  Welcome to your DecodeLabs To-Do Manager!")
    print("  Build: 2026 | Programmed by: Sneha Haseja\n")

    while True:
        show_menu()

        choice = input("\n  Enter your choice: ").strip()

        if choice == "1":
            task_input = input("\n  Enter task description: ")
            add_task(task_input)

        elif choice == "2":
            view_tasks()

        elif choice == "3":
            try:
                task_id = int(input("\n  Enter Task ID to edit: "))
                new_task = input("  Enter new description: ")
                edit_task(task_id, new_task)

            except ValueError:
                print("\n  Please enter a valid numeric Task ID.\n")

        elif choice == "4":
            try:
                task_id = int(input("\n  Enter Task ID to delete: "))
                delete_task(task_id)

            except ValueError:
                print("\n  Please enter a valid numeric Task ID.\n")

        elif choice == "5":
            try:
                task_id = int(input("\n  Enter Task ID to mark completed: "))
                mark_task_completed(task_id)

            except ValueError:
                print("\n  Please enter a valid numeric Task ID.\n")

        elif choice == "6":
            print("\n  Goodbye! Keep building.\n")
            break

        else:
            print("\n  Invalid choice. Please enter 1-6.\n")


if __name__ == "__main__":
    main()