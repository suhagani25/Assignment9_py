tasks = []


def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added!")


def view_tasks():
    if len(tasks) == 0:
        print("No tasks available")
    else:
        for i in range(len(tasks)):
            print(i + 1, tasks[i])


def delete_task():
    view_tasks()

    if len(tasks) > 0:
        number = int(input("Enter task number to delete: "))
        if number >= 1 and number <= len(tasks):
            tasks.pop(number - 1)
            print("Task deleted!")
        else:
            print("Invalid task number")


while True:

    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        delete_task()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
