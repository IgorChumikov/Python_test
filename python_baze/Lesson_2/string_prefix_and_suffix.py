phone_number = "+79997827777"

# Проверяем, с каких префиксов начинается номер.
print(phone_number.startswith("+7"))  # True
print(phone_number.startswith("+1"))  # False
print(phone_number.startswith("8"))   # False


file_name = "document.pdf"

# Проверяем расширение файла.
print(file_name.endswith(".pdf"))  # True
print(file_name.endswith(".jpg"))  # False
print(file_name.endswith(".txt"))  # False
