import os

FILE = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return f.read().splitlines()

def save_tasks(tasks):
    with open(FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def add_task(tasks):
    task = input("Enter new task: ")
    tasks.append("[ ] " + task)

def view_tasks(tasks):
    if not tasks:
        print("No tasks found")
        return
    for i, task in enumerate(tasks, 1):
        print(i, task)

def delete_task(tasks):
    view_tasks(tasks)
    num = int(input("Enter task number to delete: "))
    tasks.pop(num - 1)

def complete_task(tasks):
    view_tasks(tasks)
    num = int(input("Enter task number to mark complete: "))
    tasks[num - 1] = tasks[num - 1].replace("[ ]", "[✔]")

def main():
    tasks = load_tasks()

    while True:
        print("\n1 Add Task")
        print("2 View Tasks")
        print("3 Delete Task")
        print("4 Complete Task")
        print("5 Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_task(tasks)

        elif choice == "2":
            view_tasks(tasks)

        elif choice == "3":
            delete_task(tasks)

        elif choice == "4":
            complete_task(tasks)

        elif choice == "5":
            save_tasks(tasks)
            break

        else:
            print("Invalid option")

main()