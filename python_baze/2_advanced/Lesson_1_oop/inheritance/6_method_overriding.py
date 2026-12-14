class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        print(f"{self.name} работает")


class TesterQA(Employee):
    # Подкласс наследует __init__(), а для work() задаёт свою реализацию.
    def work(self):
        print(f"{self.name} тестирует код")


tester = TesterQA("Daniil", "300k")
tester.work()
