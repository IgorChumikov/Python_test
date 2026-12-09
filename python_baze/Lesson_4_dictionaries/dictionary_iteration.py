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
