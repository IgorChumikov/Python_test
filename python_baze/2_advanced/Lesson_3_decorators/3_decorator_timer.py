import time


def decorator_timer(func):
    def wrapper(*args, **kwargs):
        # perf_counter() подходит для измерения прошедшего времени.
        start = time.perf_counter()
        # Передаём исходной функции позиционные и именованные аргументы.
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"Время исполнения: {elapsed:.3f} с")

        # Возвращаем результат исходной функции через обёртку.
        return result

    return wrapper


@decorator_timer
def load_file(seconds):
    print("Загружаю какой-то файл")
    time.sleep(seconds)


@decorator_timer
def multiply(a, b):
    print("Считаю...")
    time.sleep(1)
    return a * b


load_file(0.5)
load_file(1)
print(multiply(a=2, b=6))  # 12
