import time


def decorator_timer(func):
    def wrapper():
        print("начало исполнения")
        func()
        print("конец исполнения")

    return wrapper


# @decorator_timer равнозначно записи load_file = decorator_timer(load_file).
@decorator_timer
def load_file():
    print("Загружаю какой-то файл")
    time.sleep(2)  # Имитируем загрузку.


load_file()
