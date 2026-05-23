from flask import Flask
import socket

app = Flask(__name__)

<<<<<<< HEAD
@app.route("/")
def hello():
    return f"Hello from {socket.gethostname()}"

@app.route("/health")
def health():
    return "OK", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
=======
@app.route('/')
def hello():
    return f"Hello from container! Hostname: {socket.gethostname()}"

@app.route('/health')
def health():
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
>>>>>>> edcb24ef639dd0fba53d140ced1c602f00780193
