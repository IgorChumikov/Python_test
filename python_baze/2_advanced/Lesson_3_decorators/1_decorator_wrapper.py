import time


def decorator_timer(func):
    # Обёртка добавляет действия до и после вызова исходной функции.
    def wrapper():
        print("начало исполнения")
        func()
        print("конец исполнения")

    # Возвращаем саму обёртку. Она выполнится при вызове load_file().
    return wrapper


def load_file():
    print("Загружаю какой-то файл")
    time.sleep(2)  # Имитируем загрузку.


# Теперь имя load_file указывает на обёртку.
load_file = decorator_timer(load_file)

load_file()
load_file()
