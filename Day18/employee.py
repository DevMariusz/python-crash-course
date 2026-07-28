class Employee:
    def __init__(self,name,hourly_rate=0):
        self.name = name
        self.hourly_rate = hourly_rate
    def __str__(self) -> str:
        message = f"Name: {self.name}  Rate: ${self.hourly_rate}/hour"
        return message
    def weekly_pay(self,hours_worked=0):
        return self.hourly_rate*hours_worked

class SalariedEmployee(Employee):
    def __init__(self,name,annal_salary):
        super().__init__(name)
        self.annal_salary = annal_salary
    def __str__(self) -> str:
        message = f"Name: {self.name}  Salary: ${self.annal_salary} per year."
        return message
    def weekly_pay(self,hours_worked=0):
        return self.annal_salary/52

class ContractEmployee(Employee):
    def __init__(self,name,hourly_rate,weekly_cap=40):
        super().__init__(name,hourly_rate)
        self.weekly_cap = weekly_cap
    def weekly_pay(self, hours_worked=0):
        return min(hours_worked,self.weekly_cap)*self.hourly_rate

def print_payroll():
    for employee in employee_list:
        print(f"{employee.name} weekly pay: ${employee.weekly_pay(40)}")


employee_list = []

alan = Employee("Alan",25)
employee_list.append(alan)
mariusz = SalariedEmployee("Mariusz",150000)
employee_list.append(mariusz)
john = ContractEmployee("John",30,35)
employee_list.append(john)

# add new employee            "name = Employee/or/SalariedEmployee/or/ContractEmployee("name",hourly wage or salary, hourly cap if contractor)"
# then add to employee list      "employee_list.append(name)"

    #example - add employee
    # john = ContractEmployee("John",30,35)
    # employee_list.append(john)


#or in one line - "employee_list.append(Employee("name",hourly wage or salary, hourly cap if contractor))"

    #example - add employee on one line
    # employee_list.append(SalariedEmployee("Mariusz",150000))

#Employee methods:
    #print info - print(employee_list[0])
    #print name - print(employee_list[0].name)
    #print hourly rate - print(employee_list[0].hour_rate)
    #print weekly pay - print(employee_list[0].weekly_pay(hours worked))
    #print_payroll() - prints all employees and their weekly pay

    #example - print list
    # for employee in employee_list:
    #     print(f"{employee.name} weekly pay: ${employee.weekly_pay(40)}")

print_payroll()