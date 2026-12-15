"""Test Monitoring Dashboard — demo server.

Serves generated sample data only. No internal APIs, no company data,
no unit serial numbers.
"""
from collections import Counter

from flask import Flask, jsonify, send_from_directory

from demo_data import generate_passed_history, generate_units

app = Flask(__name__, static_folder="static")


@app.route("/")
def index():
    return send_from_directory("static", "dashboard.html")


@app.route("/api/demo/units")
def units():
    data = generate_units()
    summary = Counter(u["status"] for u in data)
    failures = Counter(u["symptom"] for u in data if u["status"] == "FAILED" and u["symptom"])
    return jsonify(
        {
            "demo": True,
            "total": len(data),
            "summary": {
                "running": summary.get("RUNNING", 0),
                "passed": summary.get("PASSED", 0),
                "failed": summary.get("FAILED", 0),
                "hung": summary.get("HUNG", 0),
                "alert": summary.get("ALERT", 0),
            },
            "major_failures": [
                {"symptom": symptom, "count": count}
                for symptom, count in failures.most_common()
            ],
            "units": data,
            "passed_history": generate_passed_history(),
        }
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
