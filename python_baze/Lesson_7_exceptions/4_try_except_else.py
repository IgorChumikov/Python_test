try:
    number = int(input("Введи число: "))
    print(10 / number)
except Exception as error:
    print(f"Произошла какая-то ошибка: {error}")
else:
    # else выполняется, если блок try завершился без исключения.
    # Здесь можно обработать результат успешной операции.
    print("Ошибка не произошла!!")
