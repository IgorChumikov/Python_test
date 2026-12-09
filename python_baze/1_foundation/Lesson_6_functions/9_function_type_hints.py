# Аннотации указывают ожидаемые типы параметров, а -> float — тип результата.
# Редактор может проверить аннотации. При вызове Python сам их не проверяет.
def calculate_total(price: float, quantity: int, has_discount: bool) -> float:
    total = price * quantity

    if has_discount:
        total -= 10

    return total


print(calculate_total(price=15.0, quantity=2, has_discount=True))  # 20.0
