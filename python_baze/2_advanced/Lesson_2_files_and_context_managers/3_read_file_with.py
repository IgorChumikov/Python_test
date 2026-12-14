from pathlib import Path

file_path = Path(__file__).with_name("data.txt")

# as file даёт имя открытому файлу, чтобы обращаться к нему внутри блока.
with open(file_path, "r", encoding="utf-8") as file:
    print(file.read())

# with закрывает файл при выходе из блока, даже если внутри возникла ошибка.
print(file.closed)  # True
