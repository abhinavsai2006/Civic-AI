# Civic AI App

[![CI](.github/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)

AI-powered civic issue reporting app with citizen and municipal dashboards.

You can run it in two modes:
- Mock mode (frontend only): no backend needed, works immediately on localhost.
- Full local mode: frontend + FastAPI backend + SQLite.

## Features

- Citizen flow: upload issue photo, classify issue, submit and track reports.
- Municipal flow: priority queue, assignment, schedule/service history, staff management.
- Local mock mode: all major flows run without backend APIs.
- Optional notifications: SMTP-based email alerts.

## Prerequisites

- Python 3.10+ (3.11 recommended)
- Windows PowerShell (commands below are PowerShell-ready)

## 1) Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## 2) Run Mock Mode (Frontend only, fastest)

This mode is best for demos and UI testing.

```powershell
python -m http.server 5500
```

Open in browser:

```text
http://localhost:5500/?mock=1
```

Notes:
- Mock mode auto-enables on localhost.
- Force real API calls with:

```text
http://localhost:5500/?mock=0
```

## 3) Run Full Local Mode (Frontend + Backend)

Terminal 1 (backend):

```powershell
.\.venv\Scripts\Activate.ps1
uvicorn src.app:app --reload --host 127.0.0.1 --port 8000
```

Terminal 2 (frontend static hosting):

```powershell
.\.venv\Scripts\Activate.ps1
python -m http.server 5500
```

Open frontend in API mode:

```text
http://localhost:5500/?mock=0
```

Optional API docs:

```text
http://127.0.0.1:8000/docs
```

## 4) Run Tests

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest -q
```

## 5) Environment Variables

Create or edit .env for local configuration.

Core:
- CORS_ORIGINS: comma-separated origins, example http://localhost:5500
- ENABLE_DEBUG_ENDPOINTS: true/false (default false)
- DEV_RETURN_OTP: true/false
- OTP_RESEND_COOLDOWN: seconds (default 60)

Email (optional):
- SMTP_HOST
- SMTP_PORT
- SMTP_USER
- SMTP_PASS
- SMTP_USE_TLS (true by default)
- FROM_EMAIL (default no-reply@example.com)
- PUBLIC_NOTIFICATION_LIST (comma-separated emails)

## 6) Main API Endpoints

- POST /report
- GET /tickets
- GET /ticket/{ticket_id}
- POST /ai/analyze
- POST /contact
- POST /assign
- POST /schedule
- GET /ticket/{ticket_id}/schedules
- GET /staff
- POST /staff
- GET /municipalities

## 7) Troubleshooting

- Frontend loads but actions fail:
	- Use mock mode URL with ?mock=1
	- Or ensure backend is running and use ?mock=0

- Port already in use:
	- Change server port, for example python -m http.server 5600
	- Update your browser URL accordingly

- Import or package errors:
	- Re-activate venv and reinstall requirements

## 8) Project Structure

- src/app.py: FastAPI entrypoint and API routes
- src/classifier.py: heuristic/text-image classifier layer
- src/score.py: priority scoring logic
- src/router.py: department routing rules
- src/db.py: SQLite persistence helpers
- app.js: frontend application logic (includes localhost mock mode)
- index.html, style.css: frontend UI
- tests/: test suite

## 9) Security Notes

- Mock mode is for local development only.
- Keep ENABLE_DEBUG_ENDPOINTS disabled in production.
- Do not commit real .env secrets.

