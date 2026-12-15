# 02:35:54 — `*args`, `**kwargs`

def show_order(*prices, **details):
    # prices — кортеж, details — словарь.
    return sum(prices), details.get("customer", "Гость")


print(show_order(120, 80, customer="Игорь"))

# Подсказка: Добавь третью цену и убери именованный аргумент.
