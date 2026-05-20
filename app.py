from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

latest_data = {
    "adc": 0,
    "voltage": 0,
    "button": False,
    "time": ""
}

pwm_value = 0

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/data", methods=["GET", "POST"])
def data():

    global latest_data

    if request.method == "POST":

        info = request.get_json()

        latest_data = {
            "adc": info.get("adc", 0),
            "voltage": info.get("voltage", 0),
            "button": info.get("button", False),
            "time": datetime.now().strftime("%H:%M:%S")
        }

        return jsonify({"status": "ok"})

    return jsonify(latest_data)

@app.route("/control_pwm", methods=["GET", "POST"])
def control_pwm():

    global pwm_value

    if request.method == "POST":

        info = request.get_json()

        pwm_value = int(info.get("pwm", 0))

        return jsonify({
            "status": "ok",
            "pwm": pwm_value
        })

    return jsonify({
        "pwm": pwm_value
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)