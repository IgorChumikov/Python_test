def draw_symbol(text, count):
    # Повторяем строку text count раз и выводим результат.
    print(text * count)


# При вызове '*' попадает в параметр text, а 5 — в count.
draw_symbol("*", 5)
draw_symbol("!", 2)
draw_symbol("$", 10)
