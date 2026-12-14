# simple to-do list, tasks are saved in tasks.json
import json
import os

FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(FILE):
        return []
    try:
        with open(FILE) as f:
            return json.load(f)
    except (OSError, ValueError):
        print("Could not read tasks.json. Fix or rename it first.")
        raise SystemExit(1)


def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def show(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for i, task in enumerate(tasks, 1):
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['title']}")


def pick(tasks):
    # returns the list index, or None if the number is wrong
    show(tasks)
    if not tasks:
        return None
    num = input("Task number: ").strip()
    if num.isdecimal() and 1 <= int(num) <= len(tasks):
        return int(num) - 1
    print("Invalid number.")
    return None


def main():
    tasks = load_tasks()

    while True:
        print("\n1.Add  2.Show  3.Mark done  4.Delete  5.Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            title = input("Task: ").strip()
            if title:
                tasks.append({"title": title, "done": False})
                save_tasks(tasks)
        elif choice == "2":
            show(tasks)
        elif choice == "3":
            i = pick(tasks)
            if i is not None:
                tasks[i]["done"] = True
                save_tasks(tasks)
        elif choice == "4":
            i = pick(tasks)
            if i is not None:
                tasks.pop(i)
                save_tasks(tasks)
        elif choice == "5":
            break
        else:
            print("Please choose 1 to 5.")


if __name__ == "__main__":
    main()
