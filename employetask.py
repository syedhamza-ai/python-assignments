class Employee:
    def __init__(self, emp_id, name):
        self.id = emp_id
        self.name = name

    def calculate_salary(self):
        return 0

    def get_info(self):
        return "ID: " + str(self.id) + ", Name: " + self.name

class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, base_salary, bonus):
        super().__init__(emp_id, name)
        self.base_salary = base_salary
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.bonus

    def get_info(self):
        return (
            "Full Time Employee -> "
            + super().get_info()
            + ", Salary: "
            + str(self.calculate_salary())
        )


class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, hourly_rate, hours_worked):
        super().__init__(emp_id, name)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked
    
    def get_info(self):
        return (
            "Part Time Employee -> "
            + super().get_info()
            + ", Salary: "
            + str(self.calculate_salary())
        )


class Contractor(Employee):
    def __init__(self, emp_id, name, daily_rate, days_worked):
        super().__init__(emp_id, name)
        self.daily_rate = daily_rate
        self.days_worked = days_worked

    def calculate_salary(self):
        return self.daily_rate * self.days_worked

    def get_info(self):
        return (
            "Contractor -> "
            + super().get_info()
            + ", Salary: "
            + str(self.calculate_salary())
        )

emp1 = FullTimeEmployee(101, "Ali", 50000, 10000)
emp2 = PartTimeEmployee(102, "Hamza", 500, 40)
emp3 = Contractor(103, "Ahmed", 3000, 20)



print(emp1.get_info())
print(emp2.get_info())
print(emp3.get_info())
