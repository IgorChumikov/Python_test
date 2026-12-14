from pathlib import Path

# Ищем data.txt рядом со скриптом, чтобы рабочая папка запуска не имела значения.
file_path = Path(__file__).with_name("data.txt")

# Режим "r" открывает файл для чтения, а UTF-8 позволяет прочитать кириллицу.
file = open(file_path, "r", encoding="utf-8")
print(file.read())

# При ручном открытии файл нужно закрыть. С with он закроется автоматически.
file.close()
