from colorama import Fore, Style

# Fore задаёт цвет текста в терминале.
print(Fore.GREEN + "Успех")
print(Fore.RED + "Ошибка")

# RESET_ALL сбрасывает цвет и оформление перед обычным текстом.
print(Style.RESET_ALL + "Обычный текст")
