from pathlib import Path

file_path = Path(__file__).with_name("data.txt")

# Сначала открываем файл. Если open() выдаст ошибку, закрывать ещё нечего.
file = open(file_path, "r", encoding="utf-8")
try:
    print(file.read())
finally:
    # finally закрывает файл даже при ошибке чтения.
    file.close()
