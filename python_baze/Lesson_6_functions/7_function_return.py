def double(number):
    result = number * 2
    # return возвращает значение туда, где вызвали функцию.
    return result


number = 5
doubled_number = double(number)

print(f"Результат умножения {number} на 2: {doubled_number}")
