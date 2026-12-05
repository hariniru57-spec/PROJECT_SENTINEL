
from flask import Flask, render_template, jsonify
import requests
from adaptive_ai import adaptive_ai
from gemini_ai import analyze_system

app = Flask(__name__)
BACKEND_URL = "http://10.140.159.112:8001"

@app.route("/")
def home():
    return render_template("index.html")


def get_backend_metrics():
    response = requests.get(
        f"{BACKEND_URL}/api/v1/monitor/live",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


@app.route("/api/metrics")
def metrics():
    try:
        data = get_backend_metrics()

        cpu = float(data["cpu_percent"])
        ram = float(data["memory_percent"])

        adaptive_ai.learn(cpu, ram)
        ai_result = adaptive_ai.detect(cpu, ram)

        return jsonify({
            "cpu": cpu,
            "ram": ram,
            "disk": data["disk_percent"],
            "connections": data["active_connections"],
            "process_count": data["process_count"],
            "hostname": data["hostname"],
            "system_status": data["status"],
            "ai_status": ai_result["status"],
            "ai_message": ai_result["message"]
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 502


@app.route("/api/analyze")
def analyze():
    try:
        data = get_backend_metrics()

        cpu = float(data["cpu_percent"])
        ram = float(data["memory_percent"])

        gemini_result = analyze_system(cpu, ram)

        return jsonify({
            "cpu": cpu,
            "ram": ram,
            "gemini_analysis": gemini_result
        })

    except Exception as e:
        return jsonify({
            "gemini_analysis": "Backend connection error: " + str(e)
        }), 502


if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)
