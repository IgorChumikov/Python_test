# Класс описывает, какие данные будут хранить объекты User.
class User:
    def __init__(self, name, age):
        # __init__ задаёт начальные значения. self — текущий экземпляр.
        self.name = name
        self.age = age


# Каждый вызов User() создаёт отдельный экземпляр со своими данными.
user1 = User("Kirill", 18)
user2 = User("Alexander", 32)

print(user1.name, user1.age)
print(user2.name, user2.age)
