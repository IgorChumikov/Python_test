# 04:47:06 — Дата и время

from datetime import datetime, timedelta

now = datetime.now()
tomorrow = now + timedelta(days=1)
print(f"Сегодня: {now:%d.%m.%Y}")
print(f"Завтра: {tomorrow:%d.%m.%Y}")

# Подсказка: Вычисли дату через семь дней.
