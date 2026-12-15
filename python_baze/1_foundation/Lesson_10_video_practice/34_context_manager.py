# 05:00:40 — Менеджер контекста

from tempfile import TemporaryFile

with TemporaryFile(mode="w+t", encoding="utf-8") as file:
    file.write("Привет из временного файла!")
    file.seek(0)  # Возвращаемся к началу перед чтением.
    print(file.read())

print(file.closed)  # True: with закрыл файл.

# Подсказка: Сравни file.closed внутри блока with и после него.
