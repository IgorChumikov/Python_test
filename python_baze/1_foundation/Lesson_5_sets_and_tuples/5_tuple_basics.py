levels_list = ["Junior", "Middle", "Senior"]
levels_tuple = ("Junior", "Middle", "Senior")

# Элемент списка можно заменить по индексу.
levels_list[0] = "Junior123"
print(levels_list)  # ['Junior123', 'Middle', 'Senior']

# Кортеж неизменяемый. Попытка заменить элемент вызовет TypeError.
# levels_tuple[0] = "Junior123"
print(levels_tuple)  # ('Junior', 'Middle', 'Senior')
