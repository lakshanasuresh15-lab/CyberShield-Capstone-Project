# CyberShield Security Architecture

## Purpose
Analyze authorized sample security logs and highlight repeated failed login activity.

## Architecture / data flow
```text
User selects TXT/CSV file
          |
          v
Flask upload route (2 MB limit + extension validation)
          |
          v
Read UTF-8 text in memory
          |
          v
Rule-based parser
  |-- classify login success/failure
  |-- detect IPv4-looking strings
  |-- count failed attempts per IP
          |
          v
Alert threshold (3+ failures; 10+ High)
          |
          v
Jinja HTML dashboard (escaped template output)
  |-- event summary cards
  |-- repeated-failure alerts
  |-- parsed event table
```

## Security controls
- Upload size cap to reduce oversized-file risk
- File extension allowlist
- No uploaded file is persisted to disk or database by this app
- Jinja template rendering with normal auto-escaping for user-supplied log content
- Debug mode disabled
- Localhost binding for the default run

## Trust boundaries
The uploaded file is untrusted input. It is decoded as text and classified using simple rules. The application does not execute uploaded content.

## Limitations / future improvements
- Add authentication and role-based access for multi-user use
- Add strict content-type and structured CSV validation
- Add rate limiting and audit logging
- Use a mature IP parsing library and timezone-aware event parser
- Add configurable detection rules and exportable reports
- Deploy behind HTTPS with a production server and secret/config management
