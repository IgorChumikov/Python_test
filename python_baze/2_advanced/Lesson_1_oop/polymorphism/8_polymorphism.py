class Developer:
    def work(self):
        print("Пишу код")


class Designer:
    def work(self):
        print("Рисую кнопки")


team = [Developer(), Designer()]

# У обоих объектов есть метод work(). Каждый выполняет свою реализацию.
# Для такого вызова общий родительский класс не требуется.
for member in team:
    member.work()
