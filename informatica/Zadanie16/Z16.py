#https://education.yandex.ru/ege/inf/task/ab237ce7-cec5-475e-b3c6-99bb4ba846b2

from functools import lru_cache
def F(n):
    if n > 10000:
        return 42
    if n % 2 == 0:
        return 2*n + F(n+3) + F(n+4) + F(n+6)
    else:
        return -(n + F(n+1) + F(n+3))

print(F(9996) - F(9994))