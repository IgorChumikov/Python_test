# 04:53:16 — Работа с файлами

from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as directory:
    path = Path(directory) / "notes.txt"
    path.write_text("Привет из файла!\n", encoding="utf-8")
    print(path.read_text(encoding="utf-8"), end="")

# Подсказка: Запиши две строки и выведи их количество через splitlines().
