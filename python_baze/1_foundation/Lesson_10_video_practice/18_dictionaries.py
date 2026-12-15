# 02:27:09 — Словари (dict)

student = {"name": "Игорь", "lessons": 3}
student["lessons"] += 1
print(student["lessons"])
print(student.get("language", "Не указан"))

# Подсказка: Добавь ключ language и снова вызови get().
