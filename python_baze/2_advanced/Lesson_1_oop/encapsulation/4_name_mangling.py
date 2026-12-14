class BankAccount:
    def __init__(self, balance):
        # Python преобразует имя __balance в _BankAccount__balance.
        # Это помогает избежать случайных совпадений имён в подклассах.
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

# __dict__ показывает атрибуты экземпляра и их значения.
print(account.__dict__)  # {'_BankAccount__balance': 1000}

# Преобразованное имя доступно напрямую. Обычно используют методы класса.
print(account._BankAccount__balance)  # 1000
account._BankAccount__balance = 100000
print(account._BankAccount__balance)  # 100000
