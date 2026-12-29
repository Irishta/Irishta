def main():
    tasks = []

    while True:
        print("\n1. Add task")
        print("2. View tasks")
        print("3. Remove task")
        print("4. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            task = input("New task: ").strip()
            if task:
                tasks.append(task)
                print("Task added.")
            else:
                print("Enter a task first.")

        elif choice == "2":
            if not tasks:
                print("Your list is empty.")
            for number, task in enumerate(tasks, start=1):
                print(f"{number}. {task}")

        elif choice == "3":
            try:
                number = int(input("Enter the task number to remove: "))
            except ValueError:
                print("Enter a whole number.")
                continue

            if 1 <= number <= len(tasks):
                removed = tasks.pop(number - 1)
                print(f"Removed: {removed}")
            else:
                print("That task number doesn't exist. Choose option 2 to see your tasks.")

        elif choice == "4":
            break

        else:
            print("Choose a number from 1 to 4.")


if __name__ == "__main__":
    main()
