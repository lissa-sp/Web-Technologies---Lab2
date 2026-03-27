"""
Чтение из командной строки произвольного количества слов (каждое слово – отдельный параметр
командной строки) и определение самого длинного слова (или самых длинных слов, если таких окажется
больше одного).
"""
import sys

if len(sys.argv) < 2:
    print("Укажите хотя бы одно слово")
    sys.exit()

list_of_max_len = []
max_len = 0
curr_len = 0

for word in sys.argv[1:]:
    curr_len = len(word)

    if curr_len > max_len:
        max_len = curr_len
        list_of_max_len.clear()
        list_of_max_len.append(word)
    elif curr_len == max_len:
        list_of_max_len.append(word)

if len(list_of_max_len) == 1:
    print(f"Самое длинное слово - {list_of_max_len[0]}. Длина - {len(list_of_max_len[0])}")
else :
    list_in_str = ", ".join(list_of_max_len)
    print(f"Самые длинные слова - {list_in_str}. Длина - {len(list_of_max_len[0])}")
