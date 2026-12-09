def draw_line(symbol, count=10):
    print(symbol * count)


# Позиционные аргументы передаются в порядке параметров.
draw_line("&", 8)

# Если count не передан, используется значение по умолчанию — 10.
draw_line("*")
draw_line("!")
draw_line("$")

# Переданное значение 2 используется вместо значения по умолчанию.
draw_line("$", 2)


def make_circle(x, y, radius, line_width, fill):
    # pass оставляет тело функции пустым.
    pass


# Именованные аргументы передаются в виде имя=значение.
make_circle(x=200, y=100, radius=35, line_width=2.5, fill=True)
