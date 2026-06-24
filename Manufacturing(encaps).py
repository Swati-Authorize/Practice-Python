
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def increase_salary(self, percentage):
        if percentage > 0:
            self.__salary += self.__salary*(percentage / 100)

    def get_salary(self):
        return self.__salary
    
emp = Employee("swati", 50000)
print("Current Salary:", emp.get_salary())

emp.increase_salary(10)
print("Updated Salary:", emp.get_salary())