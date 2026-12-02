
tasks = []

while True:
    print("=======================")
    print("       TO-DO LIST")
    print("=======================")
    print("1. Add task")
    print("2. Remove task")
    print("3. Mark task as completed")
    print("4. View tasks")
    print("5. Exit")
    print("=======================")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        task = input("Enter task: ")
        tasks.append({"name": task, "done": False})
        print("Task added successfully")

    elif choice == 2:
        task = input("Enter task to remove: ")
        found = False

        for t in tasks:
            if t["name"] == task:
                tasks.remove(t)
                found = True
                print("Task removed successfully")
                break

        if not found:
            print("Task is not found in the list")

    elif choice == 3:
        task = input("Enter task to mark as completed: ")
        found = False

        for t in tasks:
            if t["name"] == task:
                t["done"] = True
                found = True
                print("Task marked as completed")
                break

        if not found:
            print("Task is not found in the list")

    elif choice == 4:
        for t in tasks:
            if t["done"]:
                print("Done:", t["name"])
            else:
                print("Pending:", t["name"])

    elif choice == 5:
        print("Exiting...")
        break

    else:
        print("Invalid choice")
