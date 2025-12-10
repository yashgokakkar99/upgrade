from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello Flask"

@app.route('/about')
def about():
    return "About Page"

# @app.route('/greet', methods=['GET'])
# def greet_get():
#     return "Hello User"

# @app.route('/greet', methods=['POST'])
# def greet_post():
#     name = request.json['name']
#     return f"Hello {name}"

#Alternative for greet

@app.route('/greet', methods=['GET', 'POST'])
def greet():
    if request.method == 'GET':
        return "Hello User"
    elif request.method == 'POST':
        name = request.json['name']
        return f"Hello {name}"
    

@app.route('/square')
def square():
    num = int(request.args.get('num'))
    result = num*num
    return str(result)

if __name__ == '__main__':
    app.run(debug=True)
