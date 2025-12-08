from flask import Flask, jsonify, request, Blueprint
from time import time
from functools import wraps

app = Flask(__name__)

rate_limit_store = {}

def rate_limit():
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            print('In')
            return func(*args, **kwargs)
        return wrapper
    return decorator



@app.route('/')
def home():
    return 'Home'
if __name__ == '__main__':
    app.run(debug=True)