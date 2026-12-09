# Словарь хранит пары «ключ — значение».
author = {
    "name": "Kirill",
    "age": 18,
}

# Получаем значение по ключу "name".
print(author["name"])  # Kirill

# Если ключа "surname" нет, get() возвращает значение по умолчанию.
print(author.get("surname", "Makedonsky"))  # Makedonsky

# Присваивание обновляет значение существующего ключа.
author["age"] = 19

# Если ключа ещё нет, присваивание добавляет его в словарь.
author["is_mentor"] = True

# pop() удаляет ключ и возвращает его значение.
author.pop("name")

print(author)  # {'age': 19, 'is_mentor': True}
