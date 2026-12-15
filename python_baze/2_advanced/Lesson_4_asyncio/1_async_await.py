import asyncio


async def fetch_data():
    print("Начинаем запрос")
    # await приостанавливает корутину, позволяя другим задачам выполняться.
    await asyncio.sleep(2)  # Имитируем ожидание ответа.
    print("Запрос завершён")


# Вызов fetch_data() создаёт корутину. asyncio.run() запускает её.
asyncio.run(fetch_data())
