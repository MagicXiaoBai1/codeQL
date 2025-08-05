import os
from flask import Flask, request, render_template_string
import flask
app = Flask(__name__)



@app.route('/calc', methods=['POST'])
def calculate():
    expression = request.form.get('expression', '')
    a = [expression]
    
    with os.popen(*a) as f:
        output = f.read()
        print(f"输出: {output.strip()}")
    return '请输入表达式'

@app.route('/calc_easy', methods=['POST'])
def calculate():
    expression = request.form.get('expression', '')
    
    with os.popen(expression) as f:
        output = f.read()
        print(f"输出: {output.strip()}")
    return '请输入表达式'




if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

