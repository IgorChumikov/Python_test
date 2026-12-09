def double(number):
    result = number * 2
    # return возвращает значение туда, где вызвали функцию.
    return result


number = 5
# Возвращённое значение можно сохранить и использовать дальше.
doubled_number = double(number)

print(f"Результат умножения {number} на 2: {doubled_number}")
