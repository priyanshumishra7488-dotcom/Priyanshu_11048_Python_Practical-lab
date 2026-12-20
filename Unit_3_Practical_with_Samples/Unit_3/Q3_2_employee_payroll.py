# Name: Priyanshu Mishra | ERP: 11048 | Unit: 3 | Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id} | {self.name} | {self.department}"

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours):
        super().__init__(*args)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, *args, stipend, attendance):
        super().__init__(*args)
        self.stipend, self.attendance = stipend, attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100

employees = [
    FullTimeEmployee(1, "Aman", "IT", 30000, hra=5000, da=3000, bonus=2000),
    PartTimeEmployee(2, "Riya", "HR", 0, hourly_rate=300, hours=60),
    Intern(3, "Karan", "AI", 0, stipend=10000, attendance=90)
]

total = 0
print("MONTHLY PAYROLL REPORT")
for emp in employees:
    salary = emp.calculate_salary()
    total += salary
    print(emp.display_info(), "| Salary:", round(salary, 2))
print("Total expenditure:", round(total, 2))
