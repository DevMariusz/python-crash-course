from pathlib import Path
import csv
from openpyxl import Workbook, load_workbook

script_dir = Path(__file__).parent

file_to_open = script_dir/"employees.csv"



def test1():
    with open(file_to_open) as f:
        reader = csv.reader(f)
        for row in reader:
            print(row)
    
def test2():
    with open(file_to_open) as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(row)

def test3():
    with open(file_to_open) as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"{row['name']} works in {row['department']}")

def test4():
    '''create new csv file and add rows to it'''
    rows = [
        {"name": "Maya", "score": 95},
        {"name": "Alex", "score": 87},
        {"name": "Priya", "score": 92}
    ]

    file_to_create = script_dir/"scores.csv"

    with open(file_to_create, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "score"])
        writer.writeheader()
        writer.writerows(rows) #use writerow if adding just 1 line

def test5():
    '''read employee csv, filter engineering people, save to new csv'''
    with open(file_to_open) as f_in:
        reader = csv.DictReader(f_in)
        engineers = [row for row in reader if row["department"] == "eng"]

    file_to_create = script_dir/"engineers.csv"

    with open(file_to_create, "w", newline="") as f_out:
        writer = csv.DictWriter(f_out, fieldnames = reader.fieldnames)
        writer.writeheader()
        writer.writerows(engineers) #use writerow if adding just 1 line+
    print(f"wrote {len(engineers)} engineers to engineers.csv!")
    
def test6():
    '''create xlsx file with sample data'''
    wb = Workbook()
    ws = wb.active
    ws.title = "Sales"
    #Headers
    ws.append(["Month", "Product", "Units", "Revenue"])
    #Some fake data
    ws.append(["January", "Widget", 45, 2250])
    ws.append(["January", "Gadget", 32, 3200])
    ws.append(["February", "Widget", 52, 2600])
    ws.append(["February", "Gadget", 41, 4100])
    ws.append(["March", "Widget", 38, 1900])
    ws.append(["March", "Gadget", 29, 2900])
    wb.save("sales.xlsx") # may need to put path here

    print("Created sales.xlsx")

def test7():
    '''read and write to excel file'''
    wb = load_workbook("sales.xlsx")
    ws = wb["Sales"]

    for row in ws.iter_rows(min_row=2, values_only=True):
        month, product, units, revenue = row
        print(f"{month}: {product} - {units} units, ${revenue}")







#test1()
#test2()
#test3()
#test4()
#test5()
#test6()
test7()
