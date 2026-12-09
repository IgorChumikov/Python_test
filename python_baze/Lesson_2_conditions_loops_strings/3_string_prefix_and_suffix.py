phone_number = "+79997827777"

# Проверяем, с каких префиксов начинается номер.
# startswith() проверяет начало строки и возвращает True или False.
print(phone_number.startswith("+7"))  # True
print(phone_number.startswith("+1"))  # False
print(phone_number.startswith("8"))   # False


file_name = "document.pdf"

# Проверяем расширение файла.
# endswith() проверяет, заканчивается ли строка указанным текстом.
print(file_name.endswith(".pdf"))  # True
print(file_name.endswith(".jpg"))  # False
print(file_name.endswith(".txt"))  # False


phone_number = "    +79997827777    "
# strip() возвращает строку без пробелов, табуляций и переносов строк по краям.
phone_number = phone_number.strip()
print(phone_number)

if phone_number.startswith("+7"):
    print("Российский номер")
else:
    print("Неизвестный номер")

print(phone_number.endswith("777"))  # True

phone_number = "    +79997827777    "

# Проверяем начало очищенной строки. В phone_number остаётся исходная строка.
if phone_number.strip().startswith("+7"):
    print("Российский номер")
else:
    print("Неизвестный номер")

# Из-за пробелов в конце исходная строка не заканчивается на «777».
print(phone_number.endswith("777"))  # False

# replace() возвращает новую строку, заменяя все вхождения «+7» на «8».
print(phone_number.replace("+7", "8"))

# count("7") считает, сколько раз цифра «7» встречается в строке.
print(phone_number.count("7"))
