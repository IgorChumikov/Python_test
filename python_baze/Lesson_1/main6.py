

# Задание 1
# Дана строка: work = "ha" Выведи смех из 7 повторений подряд. Ожидаемый результат: hahahahahahaha

print("Задание 1")
work = "ha"
print(work * 7)

print()

#  Задание 2. Арифметические операторы a = 17 b = 4 и Выведи по отдельности результаты операций:
# - a / b
# - a // b
# - a % b
# - a ** b

print("Задание 2")

a = 17
b = 4

print(a / b)
print(a // b)
print(a % b)
print(a ** b)

print()

# Задание 3. Преобразование типов Даны строки: x = "2026" y = "17.77" Преобразуй:
# - x в int;
# - x в float;
# - y в float.

print("Задание 3")
x = "2026"
y = "17.77"

print(int(x))
print(float(x))
print(float(y))

print()

# Задание 4. Исправление ошибки Дан код: Исправь его так, чтобы он работал и выводил:
# Total: 150

print("Задание 4")

total = 100
bonus = "50"

bonus = int(bonus)
total += bonus


print("Total: " + str(total))

print()

# Задание 5. Ошибка преобразования Дана строка: price = "12a" Попробуй преобразовать её в int. В комментарии напиши, какая ошибка возникает и почему.
# price = "12a"
# price = int(price)
# print(price)
# ValueError: invalid literal for int() with base 10: '12a'

# Задание 6. Логический тип данных
# Напиши 6 строк кода, которые выводят результат bool() для следующих значений:

print("Задание 6")

print(bool(0))
print(bool(1))
print(bool(0.0))
print(bool(""))
print(bool("0"))
print(bool(None))