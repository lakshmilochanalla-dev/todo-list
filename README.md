# To-Do List

A simple command-line to-do list made with Python. It needs no extra packages.
Tasks are saved in a file called `tasks.json`, so they stay after you close the program.

## How to use it

Open a terminal in this folder, then run:

```bash
python todo.py add "Buy milk"    # Add a task
python todo.py list              # Show all tasks
python todo.py done 1            # Mark task 1 as done
python todo.py remove 1          # Remove task 1
python todo.py clear             # Remove all tasks
python todo.py                   # Show help
```

## Example

```
$ python todo.py add "Buy milk"
Added: "Buy milk"
$ python todo.py add "Walk the dog"
Added: "Walk the dog"
$ python todo.py list

Your to-do list:
  1. [ ] Buy milk
  2. [ ] Walk the dog

$ python todo.py done 1
Done: "Buy milk"
```

## Requirements

Python 3.6 or newer.
