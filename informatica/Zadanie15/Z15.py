#https://education.yandex.ru/ege/inf/task/8f13d075-e784-4654-ae10-7d109cee90e9
# X меньше 30,а Y меньше X => Y меньше 29, а выражение принимает 3X+Y>A
def check(A):
    """Проверяет, тождественно ли ложно выражение для данного A."""
    for x in range(30):
        for y in range(x):  # y < x, y неотрицательно
            if (3 * x + y > A) and (y < x) and (x < 30):
                return False  # нашли x,y, где выражение истинно
    return True  # выражение ложно при всех x,y

A = 0
while not check(A):
    A += 1

print(A)  