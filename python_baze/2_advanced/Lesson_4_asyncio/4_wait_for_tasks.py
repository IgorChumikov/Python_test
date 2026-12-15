import asyncio
import time


async def fetch_data(seconds):
    await asyncio.sleep(seconds)
    return f"Запрос на {seconds} с"


async def main():
    delays = (2, 4, 3)

    print("gather()")
    start = time.perf_counter()
    # gather() возвращает результаты в порядке переданных корутин.
    results = await asyncio.gather(*(fetch_data(delay) for delay in delays))
    print(results)
    print(f"Время исполнения: {time.perf_counter() - start:.2f} с")

    print("\nwait()")
    tasks = [asyncio.create_task(fetch_data(delay)) for delay in delays]
    # wait() по умолчанию ждёт все задачи и возвращает два множества.
    done, pending = await asyncio.wait(tasks)
    print(f"Завершено: {len(done)}, осталось: {len(pending)}")

    print("\nas_completed()")
    # Для этого примера запускаем новые корутины и получаем результаты по мере готовности.
    for finished_task in asyncio.as_completed([fetch_data(delay) for delay in delays]):
        result = await finished_task
        print(f"Готов результат: {result}")

    print("\nTaskGroup")
    # TaskGroup доступен с Python 3.11. При выходе из блока он ждёт все свои задачи.
    async with asyncio.TaskGroup() as group:
        tasks = [group.create_task(fetch_data(delay)) for delay in delays]

    print([task.result() for task in tasks])


asyncio.run(main())
