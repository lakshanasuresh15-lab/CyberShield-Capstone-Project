from flask import Flask, render_template, request
from pathlib import Path
from collections import Counter
from datetime import datetime
import csv
import io

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024  # 2 MB upload limit
ALLOWED_EXTENSIONS = {".csv", ".txt"}
FAILED_KEYWORDS = ("failed", "failure", "denied", "invalid password")
SUCCESS_KEYWORDS = ("success", "successful", "logged in", "login ok")


def analyze_lines(lines):
    events = []
    for line in lines:
        clean = line.strip()
        if not clean:
            continue
        lower = clean.lower()
        status = "Other"
        if any(word in lower for word in FAILED_KEYWORDS):
            status = "Failed Login"
        elif any(word in lower for word in SUCCESS_KEYWORDS):
            status = "Successful Login"
        # This demo accepts common plain-text records and CSV-like lines.
        parts = [part.strip() for part in clean.replace(",", " ").split()]
        ip = next((part for part in parts if part.count(".") == 3 and all(p.isdigit() for p in part.split("."))), "Unknown")
        events.append({"message": clean, "status": status, "ip": ip})
    failed = [event for event in events if event["status"] == "Failed Login"]
    ip_counts = Counter(event["ip"] for event in failed if event["ip"] != "Unknown")
    alerts = [
        {"ip": ip, "count": count, "severity": "High" if count >= 10 else "Medium"}
        for ip, count in ip_counts.most_common()
        if count >= 3
    ]
    return events, alerts


@app.route("/", methods=["GET", "POST"])
def index():
    events, alerts, error, filename = [], [], None, "sample_logs.txt"
    if request.method == "POST":
        upload = request.files.get("logfile")
        if not upload or not upload.filename:
            error = "Choose a .txt or .csv log file first."
        else:
            suffix = Path(upload.filename).suffix.lower()
            if suffix not in ALLOWED_EXTENSIONS:
                error = "Unsupported file type. Upload only .txt or .csv files."
            else:
                try:
                    content = upload.read().decode("utf-8", errors="replace")
                    events, alerts = analyze_lines(content.splitlines())
                    filename = Path(upload.filename).name
                except Exception:
                    error = "The file could not be processed. Please check its format."
    else:
        sample_path = Path(__file__).with_name("sample_logs.txt")
        events, alerts = analyze_lines(sample_path.read_text(encoding="utf-8").splitlines())
    return render_template("index.html", events=events, alerts=alerts, error=error, filename=filename)


@app.errorhandler(413)
def too_large(_error):
    return "File too large. Maximum upload size is 2 MB.", 413


if __name__ == "__main__":
    # Local learning/demo app. Do not use Flask's development server in production.
    app.run(host="127.0.0.1", port=5000, debug=False)
