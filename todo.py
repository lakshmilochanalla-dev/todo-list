#!/usr/bin/env python3
"""A simple command-line to-do list that saves tasks to a JSON file."""

import json
import os
import sys

TASKS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2)


def add_task(text):
    tasks = load_tasks()
    tasks.append({"task": text, "done": False})
    save_tasks(tasks)
    print(f'Added: "{text}"')


def list_tasks():
    tasks = load_tasks()
    if not tasks:
        print("Your to-do list is empty.")
        return
    print("\nYour to-do list:")
    for i, item in enumerate(tasks, 1):
        mark = "x" if item["done"] else " "
        print(f"  {i}. [{mark}] {item['task']}")
    print()


def complete_task(number):
    tasks = load_tasks()
    if 1 <= number <= len(tasks):
        tasks[number - 1]["done"] = True
        save_tasks(tasks)
        print(f'Done: "{tasks[number - 1]["task"]}"')
    else:
        print(f"No task with number {number}.")


def remove_task(number):
    tasks = load_tasks()
    if 1 <= number <= len(tasks):
        removed = tasks.pop(number - 1)
        save_tasks(tasks)
        print(f'Removed: "{removed["task"]}"')
    else:
        print(f"No task with number {number}.")


def clear_tasks():
    save_tasks([])
    print("Cleared all tasks.")


def show_help():
    print(
        """To-do list commands:
  python todo.py add "Buy milk"   Add a task
  python todo.py list             Show all tasks
  python todo.py done 1           Mark task 1 as done
  python todo.py remove 1         Remove task 1
  python todo.py clear            Remove all tasks
  python todo.py                  Show this help"""
    )


def main():
    args = sys.argv[1:]
    if not args:
        show_help()
        return

    command = args[0].lower()

    if command == "add":
        text = " ".join(args[1:]).strip()
        if not text:
            print('Please give the task text, for example: python todo.py add "Buy milk"')
        else:
            add_task(text)
    elif command == "list":
        list_tasks()
    elif command == "done":
        if len(args) < 2 or not args[1].isdigit():
            print("Please give a task number, for example: python todo.py done 1")
        else:
            complete_task(int(args[1]))
    elif command == "remove":
        if len(args) < 2 or not args[1].isdigit():
            print("Please give a task number, for example: python todo.py remove 1")
        else:
            remove_task(int(args[1]))
    elif command == "clear":
        clear_tasks()
    else:
        show_help()


if __name__ == "__main__":
    main()
