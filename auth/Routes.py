from flask import Blueprint, request, jsonify

auth = Blueprint('auth', __name__)

@auth.route('/login')
def login():
    return "Login Page"

@auth.route('/register')
def register():
    return "Register Page"
