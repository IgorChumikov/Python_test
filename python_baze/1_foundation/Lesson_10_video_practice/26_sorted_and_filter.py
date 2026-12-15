# 03:24:45 — Функции sorted и filter

numbers = [5, 1, 4, 2]
print(sorted(numbers))


def is_even(number):
    return number % 2 == 0


print(list(filter(is_even, numbers)))
print(numbers)  # Исходный список остался прежним.

# Подсказка: Передай reverse=True в sorted() и сравни вывод.
