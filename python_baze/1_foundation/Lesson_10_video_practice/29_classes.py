# 03:43:42 — Классы

class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Привет, я {self.name}!"


student = Student("Игорь")
print(student.greet())

# Подсказка: Создай второй экземпляр с другим именем и вызови greet().
