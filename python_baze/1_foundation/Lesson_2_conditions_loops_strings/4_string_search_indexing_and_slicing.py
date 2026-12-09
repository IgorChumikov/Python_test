# Создаём строку
name = "Kirill Makedonsky"

# Проверяем наличие подстроки в строке
# Поиск через in учитывает регистр букв.
print("Kirill" in name)  # True
print("rill" in name)    # True
print("Igor" in name)    # False
print("kirill" in name)  # False

print()

# Создаём строку с номером телефона
phone_number = "89991234567"

# Получаем символы по индексам
print(phone_number[0])  # 8
print(phone_number[1])  # 9
print(phone_number[4])  # 1

# Обращение к несуществующему индексу
# Если индекс выходит за границы строки, Python вызывает IndexError.
# print(phone_number[15])  # IndexError
print()

language = "Python"
# Получаем последний символ
print(language[-1])  # n
# Получаем предпоследний символ
print(language[-2])  # o
# Получаем первый символ через отрицательный индекс
print(language[-6])  # P

print()

# Получаем символы с индекса 1 до 4 (не включительно)
print(phone_number[1:4])  # 999
# Используем положительный и отрицательный индексы
print(language[1:-2])  # yth
