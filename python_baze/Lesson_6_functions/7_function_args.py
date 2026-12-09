def get_sum(*args):
    # *args собирает позиционные аргументы в кортеж.
    total = 0

    for number in args:
        total += number

    return total


print(get_sum(1, 2))  # 3
print(get_sum(1, 2, 3))  # 6
print(get_sum(5, 10, 15, 20))  # 50
