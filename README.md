# CyberShield – Security Log Analyzer

A beginner-friendly defensive cybersecurity capstone built with Python and Flask. It parses uploaded TXT/CSV-style log lines, classifies login activity, counts repeated failed logins by IP, and displays a dashboard with alerts.

## Features
- Upload `.txt` or `.csv` files (2 MB maximum)
- Classify successful, failed, and other events using simple keyword rules
- Detect IP addresses in log lines
- Flag IPs with 3 or more failed login attempts (10+ = High severity)
- Responsive dashboard with event and alert tables
- Upload content is processed in memory and is not stored in a database

## Technology
Python 3, Flask, HTML, CSS, Jinja templates.

## Run locally on Windows
1. Install Python 3.10+ from https://www.python.org/downloads/ and enable **Add Python to PATH**.
2. Extract this project ZIP to a folder.
3. Open the folder in VS Code.
4. In VS Code, choose Terminal → New Terminal.
5. Run:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

6. Open http://127.0.0.1:5000 in your browser.
7. Try the included `sample_logs.txt`, or upload your own authorized sample log.

## Detection logic
- Lines containing `failed`, `failure`, `denied`, or `invalid password` are classified as failed logins.
- Lines containing `success`, `successful`, `logged in`, or `login ok` are classified as successful logins.
- IP addresses are extracted using a simple IPv4-looking pattern.
- An alert is created for an IP with at least 3 failed events; 10 or more is labeled High.

## Security notes and limitations
- This is a learning prototype, not a production SIEM or a complete threat detection system.
- Keyword rules can produce false positives/negatives and do not understand every log format.
- Use only logs you own or have permission to analyze. Sample data is fictional.
- Flask's built-in server is for local development. Use a production WSGI server and additional controls before public deployment.
- The demo does not implement authentication or user roles. Do not expose it publicly with sensitive logs.
- Uploads are size-limited and file extension checked, but file contents are treated as text.

## Project structure
```text
CyberShield_Capstone/
├── app.py
├── requirements.txt
├── sample_logs.txt
├── templates/
│   └── index.html
├── static/
│   └── style.css
└── docs/
    ├── architecture.md
    ├── testing_report.md
    ├── demo_script.md
    └── deployment_guide.md
```

## Capstone deliverables checklist
- [x] Source code and README
- [x] Security architecture document
- [x] Sample logs
- [ ] Test the application and complete test report with actual results
- [ ] Record demo video
- [ ] Publish repository to GitHub
- [ ] Deploy a public demo safely (no sensitive data)
- [ ] Publish LinkedIn post with repository/demo links
