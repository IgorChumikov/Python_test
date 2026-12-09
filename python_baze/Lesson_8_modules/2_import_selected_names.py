# from ... import ... добавляет в текущий файл только указанные имена.
from config import MENTOR_NAME, print_mentor_info

# Эти имена доступны напрямую, без префикса config.
print(MENTOR_NAME)
print_mentor_info()
