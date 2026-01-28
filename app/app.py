from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify(message="Welcome to PwC Financial Services", status="Health OK")

if __name__ == '__main__':
    # CRITICAL INTERVIEW POINT: host='0.0.0.0' is mandatory for Docker containers.
    # It tells the app to listen on all network interfaces, not just localhost.
    app.run(host='0.0.0.0', port=5000)
