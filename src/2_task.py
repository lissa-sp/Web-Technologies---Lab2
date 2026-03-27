"""
Генерацию HTML-таблицы с указанным количеством строк (передаётся как параметр командной строки);
в каждой строке таблицы должен быть указан её номер.
"""
STYLE_TD1 = "style =\"border: 1px solid black; width: 10px\"" #styles for 1 column
STYLE_TD2 = "style =\"border: 1px solid black;\"" #styles for 2 column
STYLE_TABLE = "style = \" width: 500px; border: 1px solid black; border-collapse: collapse\""

import sys

if len(sys.argv) < 2:
    print("Укажите количество строк в таблице")
    sys.exit()

try:
    amount_of_rows = int(sys.argv[1])
except ValueError:
    print("Параметр должен определять количество строк, то есть быть целым числом")
    sys.exit()

html = f"<html>\n <body>\n  <table {STYLE_TABLE}>\n"

for row in range(amount_of_rows):
    html += f"    <tr> <td {STYLE_TD1}> {row+1} </td> <td {STYLE_TD2}> </td> </tr>\n"

html += "    </table>\n  </body>\n</html>"

print(html)

#Create html-file
try:
    with open("table_2.html", "w") as my_file:
        my_file.write(html)
        print(f"\nКод таблицы сохранен в {my_file.name}")
except Exception as e:
    print(f"Произошла ошибка при работе с файлом: {e}")
