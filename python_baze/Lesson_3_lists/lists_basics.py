# Список может содержать значения разных типов.
items = ["stroka1", 15, 5.2, "stroka2"]

print(items)
print(type(items))  # <class 'list'>

# Индекс 0 даёт первый элемент списка.
print(items[0])  # stroka1

# len() возвращает количество элементов списка.
print(len(items))  # 4

# in проверяет, есть ли значение в списке.
print(15 in items)  # True
