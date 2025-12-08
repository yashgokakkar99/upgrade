from functools import wraps
from flask import Flask, request

def require_role(role):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            get_role = reques.headers.get('ROLE')
            if(get_role != role):
                return "Forbidden"
            return func(*args, **kwargs)
        return wrapper
    return decorator





