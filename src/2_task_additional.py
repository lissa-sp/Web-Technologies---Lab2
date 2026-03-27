"""
Генерацию HTML-таблицы с указанным количеством строк (передаётся как параметр командной строки),
цвет фона которых меняется от белого к чёрному (количество «шагов» такого изменения фона должно быть
равно количеству строк таблицы).
"""

import sys

STYLE_TABLE = 'style = "width: 500px; height: 80px; border: 1px solid black; border-collapse: collapse"'
STYLE_TABLE_TD = 'style = "border: 1px solid black; width: 10px; background-color: '

if len(sys.argv) < 2:
    print("Укажите количество строк в таблице")
    sys.exit()

try:
    amount_of_rows = int(sys.argv[1])
except ValueError:
    print("Параметр должен определять количество строк, то есть быть целым числом")
    sys.exit()

html = f"<html>\n <body>\n  <table {STYLE_TABLE}>\n"

if amount_of_rows == 1:
    inc = 0
else:
    inc = 255 / (amount_of_rows - 1)

rgb = [255, 255, 255]

for row in range(amount_of_rows):
    html += f'   <tr> <td {STYLE_TABLE_TD}rgb({int(rgb[0])},{int(rgb[1])},{int(rgb[2])});"></td> </tr>\n'
    rgb[0] -= inc
    rgb[1] -= inc
    rgb[2] -= inc

html += "  </table>\n </body>\n</html>"

print(html)

try:
    with open("table_2_add.html", "w") as my_file:
        my_file.write(html)
        print(f"\nКод таблицы сохранен в {my_file.name}")
except Exception as e:
    print(f"Произошла ошибка при работе с файлом: {e}")
