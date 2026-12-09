def print_info(**kwargs):
    # **kwargs собирает именованные аргументы в словарь.
    print(kwargs)


print_info(country="Greece", city="Pella", king="Alexander", info=123)
