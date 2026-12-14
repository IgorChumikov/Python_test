from abc import ABC, abstractmethod


# ABC помогает задать общий интерфейс для подклассов.
class Employee(ABC):
    # Пока work() не реализован, создать экземпляр класса нельзя.
    @abstractmethod
    def work(self):
        pass


class Developer(Employee):
    def work(self):
        print("Пишу код")


class Designer(Employee):
    def work(self):
        print("Рисую кнопки")


team = [Developer(), Designer()]

# У всех участников есть work(), но каждый выполняет свою реализацию.
for member in team:
    member.work()
