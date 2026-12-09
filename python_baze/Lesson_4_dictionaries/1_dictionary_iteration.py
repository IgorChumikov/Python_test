author = {
    "name": "Kirill",
    "age": 18,
    "is_mentor": True,
}

# keys() позволяет перебрать ключи словаря.
for key in author.keys():
    print(key)

# Превращаем ключи в список.
print(list(author.keys()))

# values() позволяет перебрать значения словаря.
for value in author.values():
    print(value)

# items() позволяет перебрать пары (ключ, значение).
for pair in author.items():
    print(pair)

# Распаковываем каждую пару в две переменные: ключ и значение.
for key, value in author.items():
    print(f"Ключ: {key}, значение: {value}")
