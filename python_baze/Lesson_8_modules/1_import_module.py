# import config загружает модуль из соседнего файла config.py.
import config

# Через точку обращаемся к константам и функциям модуля.
print(config.MENTOR_NAME)
print(config.MENTOR_LANGUAGE)
print("")
config.print_mentor_info()
