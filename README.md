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
How to actually start it step by step breakdown

To run AgentGate locally, download and extract the repository ZIP (or run git clone [https://github.com/Kunjal2277/Agent-Gate.git](https://github.com/Kunjal2277/Agent-Gate.git) and cd Agent-Gate), install the dependencies with pip install -r requirements.txt, and start the backend server using uvicorn firewall_server:app --reload --port 8001 so the API is live at [http://127.0.0.1:8001](http://127.0.0.1:8001). Once the server is running, open index.html in your browser to inspect requests, policy decisions, and risk scores interactively, and run python test_attack.py in a second terminal window to execute the attack verification harness.

## Project Layout

- `firewall_server.py` — FastAPI ASGI app and runtime policy gate.
- `index.html` — Interactive workbench with preset fixtures, span counters, and mutation controls.
- `test_attack.py` — Verification script for benign and adversarial requests.
- `requirements.txt` — Python dependencies.
- `.gitignore` — Excludes virtual environments, caches, and secrets.<img width="1344" height="756" alt="GATE_MODEL" src="https://github.com/user-attachments/assets/7427acae-1bce-4107-8066-e3fc7a9dd5b0" />
