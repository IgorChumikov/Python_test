# 03:34:43 — lambda функции

words = ["Python", "Go", "Rust"]
# lambda задаёт короткую функцию, которую sorted() применяет к каждому слову.
print(sorted(words, key=lambda word: len(word)))

# Подсказка: Измени ключ на lambda word: word[-1], чтобы сортировать по последней букве.
