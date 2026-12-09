def check_number(number):
    # return завершает функцию, как только найден подходящий результат.
    if number > 0:
        return "Положительное"
    elif number < 0:
        return "Отрицательное"

    return "Ноль"


print(check_number(5))   # Положительное
print(check_number(-3))  # Отрицательное
print(check_number(0))   # Ноль
