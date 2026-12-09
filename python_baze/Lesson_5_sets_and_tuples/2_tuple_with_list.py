levels = ("Junior", "Middle", "Senior", [1, 2, 3])

# Индекс -1 даёт последний элемент кортежа. Здесь это список.
# append() изменяет содержимое этого списка.
levels[-1].append(4)

print(levels)  # ('Junior', 'Middle', 'Senior', [1, 2, 3, 4])
