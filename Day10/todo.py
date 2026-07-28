from pathlib import Path
from datetime import datetime

script_dir = Path(__file__).parent

def add_item(filename):
    '''send in file name - journaling tool with date time stamps'''

    entry = input("New todo list item: ")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    with open(filename, "a") as f:
        f.write(f"[{timestamp}] {entry}\n")
    print("Entry saved!")
    add_entry = input("add another entry? (y/n): ")

    return add_entry


file_to_open = script_dir/"todo.txt"

if Path(file_to_open).exists():
    with open(file_to_open) as f:
        for n, line in enumerate(f):
            print(f"{n} {line.strip()}")
else:
    print("Creating new file to track tasks!")

add_entry = "y"

while add_entry=="y":
    add_entry = add_item(file_to_open)