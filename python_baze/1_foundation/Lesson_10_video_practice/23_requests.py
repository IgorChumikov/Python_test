# 02:59:51 — Библиотека requests

import sys

# Для сетевого примера установи requests по инструкции в файле 22.
if "--http" in sys.argv:
    import requests

    response = requests.get("https://example.com", timeout=5)
    response.raise_for_status()
    print(response.status_code)
else:
    print("Для HTTP-запроса запусти файл с аргументом --http.")

# Подсказка: После запуска с --http выведи первые 100 символов response.text.
