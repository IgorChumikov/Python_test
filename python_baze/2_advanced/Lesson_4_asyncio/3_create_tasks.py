import asyncio
import time


async def fetch_data(seconds):
    print(f"Начинаем запрос на {seconds} с")
    await asyncio.sleep(seconds)
    print(f"Запрос на {seconds} с прошёл успешно")


async def main():
    start = time.perf_counter()

    # Планируем обе задачи, прежде чем начать ждать их завершения.
    task1 = asyncio.create_task(fetch_data(2))
    task2 = asyncio.create_task(fetch_data(4))

    # gather() ждёт обе задачи. Пока одна ждёт, другая тоже может выполняться.
    await asyncio.gather(task1, task2)

    elapsed = time.perf_counter() - start
    print(f"Общее время: {elapsed:.2f} с")


asyncio.run(main())
