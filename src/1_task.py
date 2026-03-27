"""
Чтение из командной строки произвольного набора параметров и определение для
каждого параметра типа данных (дробное число, целое число, строка).
"""
import sys

for value in sys.argv[1:]:
    try:
        value = int(value)
        print(f"{value} - целое число")
    except ValueError:
        try:
            value = float(value)
            print(f"{value} - дробное число")
        except ValueError:
            print(f"{value} - строка")



