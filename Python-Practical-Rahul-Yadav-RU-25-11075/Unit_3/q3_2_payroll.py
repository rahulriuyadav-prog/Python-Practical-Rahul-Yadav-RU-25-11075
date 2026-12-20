# Name: Rahul Yadav
# Roll Number: RU-25-11075
# Unit: 3
# Question: 3.2

"""University Employee & Payroll System"""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<6}{self.name:<12}{self.department:<12}"
                f"{type(self).__name__:<20}{self.calculate_salary():>12,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, bonus=0):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = 0.20 * base_salary
        self.da = 0.10 * base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance_pct = attendance_pct

    def calculate_salary(self):
        factor = self.attendance_pct / 100
        return self.base_salary * factor


def main():
    staff = [
        FullTimeEmployee(101, "Anita", "CSE", 60000, bonus=5000),
        FullTimeEmployee(102, "Rahul", "Maths", 55000, bonus=3000),
        PartTimeEmployee(201, "Suman", "Physics", 500, 80),
        PartTimeEmployee(202, "Vikas", "CSE", 600, 60),
        Intern(301, "Pooja", "CSE", 12000, 90),
        Intern(302, "Karan", "Admin", 10000, 75),
    ]
    print("\n" + "=" * 68)
    print(f"{'ID':<6}{'Name':<12}{'Dept':<12}{'Type':<20}{'Salary (Rs.)':>12}")
    print("=" * 68)
    for emp in staff:           # polymorphic call
        print(emp.display_info())
    print("-" * 68)
    total = sum(e.calculate_salary() for e in staff)
    print(f"{'TOTAL MONTHLY EXPENDITURE':<50}{total:>12,.2f}")


if __name__ == "__main__":
    main()
