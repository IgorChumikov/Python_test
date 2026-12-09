sentence = "Я будущий Python разработчик"

# split() без аргументов разбивает строку по пробельным символам и возвращает список слов.
words = sentence.split()
print(words)  # ['Я', 'будущий', 'Python', 'разработчик']


ip_address = "127.0.0.1"

# split(".") разбивает строку по точкам.
print(ip_address.split("."))  # ['127', '0', '0', '1']

# join() объединяет слова в строку, вставляя между ними пробел.
joined_sentence = " ".join(words)
print(joined_sentence)  # Я будущий Python разработчик
