#https://education.yandex.ru/ege/inf/task/2cbe56c0-d995-4135-8f25-f3423059b3d3
from functools import cache
fd=lambda t:int(str(t)[0])
def F(t,e):
    if t>e: return 0
    if t==e: return 1
    if t<e: return F(t +fd(t), e) + F(t+3, e) + F(2*t-1,e)
print(F(42,89)*F(73,89))