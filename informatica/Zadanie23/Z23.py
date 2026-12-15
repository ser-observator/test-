#https://education.yandex.ru/ege/inf/task/2cbe56c0-d995-4135-8f25-f3423059b3d3
# from functools import cache
# fd=lambda t:int(str(t)[0])
# def F(t,e):
#     if t>e: return 0
#     if t==e: return 1
#     if t<e: return F(t +fd(t), e) + F(t+3, e) + F(2*t-1,e)
# print(F(42,89)*F(73,89))

#смотри 1.png
# def f(a,b):
#     if a==b:
#         return 1
#     if a>b:
#         return 0
#     s= a//100
#     d= a//10 % 10
#     e= a %10
#     if d<e:
#         return f(a+1,b) + f(s*100+e*10+d, b)
#     else:
#         return f(a+1,b)
# print(f(100,141))