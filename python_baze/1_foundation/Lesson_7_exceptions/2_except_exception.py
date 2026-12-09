try:
    number = int(input("Введи число: "))
    print(10 / number)
except Exception:
    # Exception перехватывает многие исключения, включая ValueError и ZeroDivisionError.
    # Отдельные обработчики полезны, когда для каждой ошибки нужна своя подсказка.
    print("Произошла какая-то ошибка")
