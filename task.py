from flask import Flask, jsonify, request, Blueprint
from time import time
from functools import wraps

app = Flask(__name__)

rate_limit_store = {}

def rate_limit(max_calls = 5, time_window = 60):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            user = request.headers.get("X-user", "guest")
            current_time = time()
            user_data = rate_limit_store.get(user, {"count": 0, "timestamp": current_time})
            # Reset if time window passed
            if current_time - user_data["timestamp"] > time_window:
                user_data = {"count": 0, "timestamp": current_time}
             # Check limit
            if user_data["count"] >= max_calls:
                return jsonify({"error": "Too Many Requests"}), 429
             # Update count
            user_data["count"] += 1
            rate_limit_store[user] = user_data
            return func(*args, **kwargs)
        return wrapper
    return decorator



@app.route('/')
def home():
    return 'Home'
if __name__ == '__main__':
    app.run(debug=True)