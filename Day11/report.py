from pathlib import Path
import csv
from openpyxl import Workbook, load_workbook
import copy

script_dir = Path(__file__).parent


def readcsv(file_name):
    file_to_open = script_dir/file_name
    filedata = []

    with open(file_to_open) as f:
        reader = csv.reader(f) #reads as list
        #reader = csv.DictReader(f) #reads as dictionary


        for row in reader:
            filedata.append(row)
        filedata.pop(0)
    return filedata


def get_departments(_filedata):
    list_of_departments = []

    for line in _filedata:
        if line[1] not in list_of_departments:
            list_of_departments.append(line[1])
    return list_of_departments


def total_salary(_filedata, _departments):
    save_data = []
    
    for department in _departments:
        total = 0
        count = 0
        
        for data in _filedata:
            if department in data:
                total += int(data[2])
                count += 1
        save_data.append({"Department":department,"Employee count":count,"Total salary":total,"Average Salary":total/count})
    return save_data


def summary_excel(name,_savedata):
    file_to_create = script_dir/name

    with open(file_to_create, "w", newline="") as f_out:
        writer = csv.DictWriter(f_out, fieldnames = ["Department", "Employee count", "Total salary", "Average Salary"])
        writer.writeheader()
        writer.writerows(_savedata)


filedata = readcsv("employees.csv")
departments = get_departments(filedata)
save_data = total_salary(filedata, departments)
summary_excel("summary.csv", save_data)
