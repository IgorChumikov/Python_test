# Цикл добавляет каждое число в список через append().
numbers = []
for number in range(6):
    numbers.append(number)

print(numbers)  # [0, 1, 2, 3, 4, 5]

# Списочное выражение создаёт такой же список в одной строке.
numbers = [number for number in range(6)]
print(numbers)  # [0, 1, 2, 3, 4, 5]

# Если остаток от деления на 2 равен 0, число чётное.
# Условие после for отбирает элементы для нового списка.
even_numbers = [number for number in range(6) if number % 2 == 0]
print(even_numbers)  # [0, 2, 4]
