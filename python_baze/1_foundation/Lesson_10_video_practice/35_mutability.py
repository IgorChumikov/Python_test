# 05:02:05 — Изменяемые и неизменяемые структуры данных

first = ["Python"]
second = first
second.append("Go")
print(first)  # Оба имени указывают на один список.

original = ("Python",)
extended = original + ("Go",)
print(original, extended)  # Сложение создаёт новый кортеж.

# Подсказка: Замени second = first на second = first.copy() и сравни вывод.
