from flask import Flask, Blueprint
from auth.Routes import auth

app = Flask(__name__)

app.register_blueprint(auth, url_prefix='/auth')

# app.register_blueprint(auth)

@app.route('/')
def home(): 
    return "Home Page"

if __name__ == '__main__':
    app.run(debug=True)
