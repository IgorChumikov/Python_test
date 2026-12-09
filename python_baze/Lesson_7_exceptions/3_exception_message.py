try:
    number = int(input("Введи число: "))
    print(10 / number)
except Exception as error:
    # as error сохраняет объект исключения в переменной внутри блока except.
    # В f-строке {error} подставляет сообщение об ошибке.
    print(f"Произошла какая-то ошибка: {error}")
