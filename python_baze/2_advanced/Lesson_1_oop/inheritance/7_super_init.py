class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def work(self):
        print(f"{self.name} работает")


class Developer(Employee):
    def __init__(self, name, salary):
        # super() позволяет вызвать __init__ родительского класса.
        # Employee сам сохраняет name и salary в экземпляре.
        super().__init__(name, salary)

    def work(self):
        print(f"{self.name} пишет код")


developer = Developer("Daniil", "300k")
developer.work()  # Daniil пишет код
print(developer.salary)  # 300k
