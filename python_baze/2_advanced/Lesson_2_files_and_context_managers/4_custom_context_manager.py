from pathlib import Path


class FileOpener:
    def __init__(self, file_path: Path, mode: str):
        self.file_path = file_path
        self.mode = mode

    def __enter__(self):
        # with вызывает __enter__(). Возвращённый файл попадёт в as file.
        self.file = open(self.file_path, self.mode, encoding="utf-8")
        return self.file

    def __exit__(self, exc_type, exc_value, traceback):
        # with передаёт сведения об исключении. При обычном выходе все три равны None.
        # Закрываем файл в любом случае. Возврат None оставляет исключение необработанным.
        self.file.close()


file_path = Path(__file__).with_name("data.txt")

with FileOpener(file_path, "r") as file:
    print(file.read())

print(file.closed)  # True
