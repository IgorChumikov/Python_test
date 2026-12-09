king = "Alexander the Great"  # Глобальная переменная.


def print_birth():
    print(king, "was born in 356 BC.")


def change_king():
    king = "Philip II of Macedon"  # Локальная переменная с тем же именем.
    print(king, "was born in 382 BC.")


def print_death():
    print(king, "died in 323 BC.")


print_birth()
change_king()
print_death()

# После вызова change_king() глобальная переменная сохраняет своё значение.
print(king)  # Alexander the Great
