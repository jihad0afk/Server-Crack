from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "list.txt"

@app.route("/save", methods=["POST"])
def save():
    username = request.form.get("username")
    password = request.form.get("password")

    if not username or not password:
        return jsonify({"success": False})

    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(DATA_FILE, "a", encoding="utf-8") as f:
        f.write(f"{username}|{password}|{time}\n")

    return jsonify({"success": True})

@app.route("/")
def home():
    return open("login.html", encoding="utf-8").read()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
