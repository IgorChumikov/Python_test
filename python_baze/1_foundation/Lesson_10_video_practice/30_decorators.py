# 04:18:52 — Декораторы

from functools import wraps


def log_call(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызываю {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


@log_call
def double(number):
    return number * 2


print(double(5))

# Подсказка: Добавь вывод после вызова func(), сохранив её результат.
