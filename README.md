# AgentGate

Runtime prompt-injection & tool-permission firewall for AI agents with span highlighting, exploit mutation testing, and side-by-side policy enforcement.

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn firewall_server:app --host 127.0.0.1 --port 8001 --reload
```

Open `http://127.0.0.1:8001/` in your browser.

## Endpoints

- `GET /` — Serves the AgentGate Payload X-Ray workbench (`index.html`).
- `POST /agent/execute` — Evaluates a requested tool call against untrusted context and enforcement mode (`ENFORCE` vs. audit/observe).
- `GET /health` — Health check endpoint.

## Running Tests

```bash
python test_attack.py
```

## Project Layout

- `firewall_server.py` — FastAPI ASGI app and runtime policy gate.
- `index.html` — Interactive workbench with preset fixtures, span counters, and mutation controls.
- `test_attack.py` — Verification script for benign and adversarial requests.
- `requirements.txt` — Python dependencies.
- `.gitignore` — Excludes virtual environments, caches, and secrets.<img width="1344" height="756" alt="GATE_MODEL" src="https://github.com/user-attachments/assets/7427acae-1bce-4107-8066-e3fc7a9dd5b0" />
