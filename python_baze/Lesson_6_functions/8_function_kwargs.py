def print_info(**kwargs):
    # **kwargs собирает именованные аргументы в словарь.
    # Имена аргументов становятся ключами словаря.
    print(kwargs)


print_info(country="Greece", city="Pella", king="Alexander", info=123)
