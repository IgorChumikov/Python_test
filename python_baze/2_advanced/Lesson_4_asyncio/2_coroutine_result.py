import asyncio


async def fetch_data():
    print("Начинаем запрос")
    await asyncio.sleep(2)
    print("Запрос прошёл успешно")
    return 42


async def main():
    # Без скобок fetch_data — сам объект функции.
    print(fetch_data)

    # Вызов создаёт корутину, а await дожидается результата.
    print(await fetch_data())  # 42


asyncio.run(main())
