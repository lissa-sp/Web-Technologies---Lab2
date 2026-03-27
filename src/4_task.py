"""
Подсчёт суммы цифр в числе, передаваемым как параметр командной строки
(например, для числа 123 сумма цифр равна 6).
"""

import sys

if len(sys.argv) < 2:
    print("Укажите целое число в качестве параметра")
    sys.exit()

try:
    number = abs(int(sys.argv[1]))
except ValueError:
    print("Число должно быть целым")
    sys.exit()

total = 0
while number != 0:
    total += number % 10
    number = number // 10

print(f"Сумма цифр числа {sys.argv[1]} равна {total}")