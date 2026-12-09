# В try помещаем код, который может вызвать исключение.
# В except обрабатываем конкретную ошибку, чтобы программа могла продолжить работу.
try:
    number = int(input("Введи число: "))
    print(10 / number)
except ZeroDivisionError:
    # Python вызывает ZeroDivisionError при делении на ноль.
    print("Произошла ошибка ZeroDivisionError")
    print("Введи число, отличное от нуля")
except ValueError:
    # Python вызывает ValueError, если значение не подходит, например int("привет").
    print("Произошла ошибка ValueError")
    print("Введи целое число")
