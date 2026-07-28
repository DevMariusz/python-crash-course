from pathlib import Path
from datetime import datetime

script_dir = Path(__file__).parent


def test1():

    file_to_open = script_dir/"notes.txt"

    # with open(file_to_open) as f:
    #     contents = f.read()
    # print(contents)

    # with open(file_to_open) as f:
    #     for line in f:
    #         print(line.strip())

    with open(file_to_open) as f:
        lines = [line.strip() for line in f]
    print(lines)



def test2(filename):
    '''send file name - test write to file, created if doesnt exist, overwrite if does exist!'''

    file_to_open = script_dir/filename

    with open(file_to_open, "w") as f:          # use "w" to overwrite and "a" to append
        f.write("Helo again, file.\n")
        f.write("this is a second line.\n")


def test3(filename):
    '''send in file name - journaling tool with date time stamps'''

    file_to_open = script_dir/filename

    entry = input("What did you do today: ")
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

    with open(file_to_open, "a") as f:
        f.write(f"[{timestamp}] {entry}\n")
    print("Entry saved!")
    add_entry = input("add another entry? (y/n): ")

    return add_entry






# test1()
# test2("output.txt")

add_entry = "y"

while add_entry=="y":
    add_entry = test3("journal.txt")