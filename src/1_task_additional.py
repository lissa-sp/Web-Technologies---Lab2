"""
Получение из GET-запроса произвольного набора параметров и определение для каждого параметра
типа данных (дробное число, целое число, строка).
"""

from flask import Flask, request

app = Flask(__name__) #создание объекта класса Flask

@app.route("/")
def func():
    result = ""
    for key, value in request.args.items():
        try:
            value = int(value)
            param_type = f"<h2> {value} - целое число.</h2>"
        except:
            try:
                value = float(value)
                param_type = f"<h2> {value} - дробное число.</h2>"
            except:
                param_type = f"<h2> {value} - строка.</h2>"

        result += param_type

    return result

if __name__ == '__main__':
    app.run()