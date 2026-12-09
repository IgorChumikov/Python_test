numbers = [2, 5, 99]

# append() добавляет один элемент в конец списка.
numbers.append(10)

print(numbers)  # [2, 5, 99, 10]

# insert(2, 1) вставляет число 1 перед элементом с индексом 2.
numbers.insert(2, 1)

print(numbers)  # [2, 5, 1, 99, 10]

# remove(5) удаляет первое вхождение числа 5.
# Если значения нет в списке, remove() вызывает ValueError.
numbers.remove(5)
print(numbers)  # [2, 1, 99, 10]

# pop(0) удаляет элемент с индексом 0 и возвращает его.
# Без индекса pop() удаляет последний элемент. Неверный индекс вызывает IndexError.
removed_number = numbers.pop(0)
print(removed_number)  # 2
print(numbers)  # [1, 99, 10]

# sort() сортирует сам список по возрастанию.
numbers.sort()
print(numbers)  # [1, 10, 99]

# reverse=True задаёт сортировку по убыванию.
numbers.sort(reverse=True)
print(numbers)  # [99, 10, 1]
