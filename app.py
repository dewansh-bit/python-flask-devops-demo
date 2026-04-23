from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Dewansh Sir! Flask app is running - CI test successful!"

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "app": "python-flask-devops-demo"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)