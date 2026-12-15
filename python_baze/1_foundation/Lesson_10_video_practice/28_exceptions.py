# 03:38:22 — Обработка исключений

for text in ("2", "0", "abc"):
    try:
        print(10 / int(text))
    except ValueError:
        print("Нужно целое число")
    except ZeroDivisionError:
        print("Делить на ноль нельзя")

# Подсказка: Добавь значение «-2» и предскажи, будет ли исключение.
