#https://education.yandex.ru/ege/inf/task/062a4793-f5f9-4b96-be39-1a81c87197f3
value = 18 * 7**108 - 5 * 49**76 + 343**35 - 50

n = abs(value)          # выражение отрицательное, берём модуль
digit_sum = 0
digits = []

while n > 0:
    d = n % 49          # очередная 49-ричная цифра: 0..48
    digits.append(d)
    digit_sum += d
    n //= 49

print("value =", value)
print("sign negative?", value < 0)
print("digit_sum =", digit_sum)
print("digits =", digits[::-1])