# 04:35:39 — Простейший telegram bot

# Локальная тренировка обработки команд Telegram-бота.
def reply(message):
    if message == "/start":
        return "Привет! Я учебный бот."
    return "Неизвестная команда"


for message in ("/start", "/help"):
    print(f"{message} → {reply(message)}")

# Подсказка: Добавь команду /help и верни список доступных команд.
