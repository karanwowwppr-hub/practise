import os

TODO_FILE = "todos.txt"

def load_todos():
    if not os.path.exists(TODO_FILE):
        return []
    with open(TODO_FILE, "r") as f:
        return [line.strip() for line in f if line.strip()]

def save_todos(todos):
    with open(TODO_FILE, "w") as f:
        for todo in todos:
            f.write(todo + "\n")

def list_todos(todos):
    if not todos:
        print("No tasks in your to-do list.")
    else:
        for i, todo in enumerate(todos, 1):
            print(f"{i}. {todo}")

def add_todo(todos):
    task = input("Enter a new to-do: ").strip()
    if task:
        todos.append(task)
        print("Task added.")
    else:
        print("Empty task not added.")

def remove_todo(todos):
    list_todos(todos)
    index = input("Enter task number to remove: ")
    if index.isdigit():
        idx = int(index) - 1
        if 0 <= idx < len(todos):
            print(f"Removed: {todos.pop(idx)}")
        else:
            print("Invalid task number.")
    else:
        print("Invalid input.")

def main():
    todos = load_todos()
    while True:
        print("\nTo-Do List Menu:")
        print("1. List tasks")
        print("2. Add task")
        print("3. Remove task")
        print("4. Quit")

        choice = input("Choose an option: ")
        if choice == "1":
            list_todos(todos)
        elif choice == "2":
            add_todo(todos)
            save_todos(todos)
        elif choice == "3":
            remove_todo(todos)
            save_todos(todos)
        elif choice == "4":
            save_todos(todos)
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()