class BankAccount:
    def __init__(self, balance):
        # Начальное подчёркивание обозначает внутренний атрибут по соглашению.
        self._balance = balance

    def deposit(self, amount):
        # Пополнение применяется только для положительной суммы.
        if amount > 0:
            self._balance += amount

    def get_balance(self):
        return self._balance


account = BankAccount(1000)

# Прямой доступ возможен, но присваивание обходит проверку в deposit().
print(account._balance)  # 1000
account._balance = 100000
print(account._balance)  # 100000

# Методы дают обычный способ пополнить счёт и прочитать баланс.
account.deposit(500)
print(account.get_balance())  # 100500
