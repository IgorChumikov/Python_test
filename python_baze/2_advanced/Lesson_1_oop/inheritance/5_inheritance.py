class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        print(f"{self.name} работает")


# TesterQA наследует __init__() и work() от Employee.
class TesterQA(Employee):
    pass


tester = TesterQA("Daniil", "300k")
tester.work()
