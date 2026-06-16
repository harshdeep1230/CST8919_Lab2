import logging
from flask import Flask, request, jsonify

app = Flask(__name__)

# Configure standard logging to stream to stdout/stderr for App Service to capture
logging.basicConfig(level=logging.INFO)

@app.route('/')
def home():
    return "Security Demo Web App is Running."

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json() or {}
    username = data.get('username')
    password = data.get('password')

    # Dummy validation logic for demonstration
    if username == "admin" and password == "SuperSecret123!":
        logging.info(f"SECURITY_EVENT: LOGIN_SUCCESS for user {username}")
        return jsonify({"message": "Login successful"}), 200
    else:
        logging.warning(f"SECURITY_EVENT: LOGIN_FAILED for user {username} from IP {request.remote_addr}")
        return jsonify({"message": "Invalid credentials"}), 401

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)