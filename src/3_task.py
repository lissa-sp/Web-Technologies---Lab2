"""
Отображение многомерной (не менее пяти уровней) структуры в браузере таким образом,
что чтобы элементы первого уровня отображались красным цветом, второго – синим, третьего – зелёным,
четвёртого – фиолетовым, пятого и далее – жёлтым.
"""

DATA = {
    'level1_01': {
        'level2_01': {

        },
        'level2_02':{
            'level3_01': {

            },
            'level3_02': {
                'level4_01': {
                    'level5_01': {

                    }
                },
                'level4_02': {

                }
            }
        },
        'level2_03':{

        }
    },
    'level1_02': {

    }
}

COLOR_OF_LEVELS = ["red", "blue", "green", "purple", "yellow"]

def get_html(data, level):
    if (level <= 5):
        color = COLOR_OF_LEVELS[level-1]
    else:
        color = COLOR_OF_LEVELS[4]

    html = "<ul>\n"
    for key, value in data.items():
        html += f'<li style = "color: {color}">{key}</li>\n'

        if value:
            html += get_html(value,level+1)

    html += "</ul>\n"
    return html

html = get_html(DATA, 1)
print(html)

try:
    with open("struct.html", "w") as my_file:
        my_file.write(html);
        print(f"HTML сохранен в {my_file.name}")
except Exception as e:
    print(f"Ошибка при работе с файлом: {e}")
