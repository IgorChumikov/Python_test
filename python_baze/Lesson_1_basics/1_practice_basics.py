# Задание 1
# Дана строка: laugh = "ha" Выведи смех из 7 повторений подряд. Ожидаемый результат: hahahahahahaha

print("Задание 1")
laugh = "ha"
print(laugh * 7)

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

# Задание 3. Преобразование типов Даны строки: year_text = "2026" price_text = "17.77" Преобразуй:
# - year_text в int;
# - year_text в float;
# - price_text в float.

print("Задание 3")
year_text = "2026"
price_text = "17.77"

print(int(year_text))
print(float(year_text))
print(float(price_text))

print()

# Задание 4. Исправление ошибки Дан код: Исправь его так, чтобы он работал и выводил:
# Total: 150

print("Задание 4")

total = 100
bonus = "50"

# int() превращает строку в число, чтобы прибавить её к total.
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
