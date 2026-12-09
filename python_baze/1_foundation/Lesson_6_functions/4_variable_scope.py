birth_year = 123


def print_alexander():
    # У функции своя локальная переменная birth_year.
    birth_year = 356
    print("Alexander the Great was born in", birth_year, "BC.")

    # locals() внутри функции показывает её локальные переменные.
    print(f"Локальная область видимости print_alexander: {locals()}")


print_alexander()

# Вне функции используется глобальная переменная birth_year.
print(birth_year)  # 123
