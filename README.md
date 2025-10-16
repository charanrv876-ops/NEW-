# Socratic Dialogue Tutor

Professional FastAPI backend and HTML/CSS/JS frontend implementing an AI-powered Socratic tutor that probes reasoning without giving direct answers.

## Features
- Reasoning engine: extracts claims, detects unstated assumptions, contradictions, and common fallacies; computes intervention points; builds a lightweight argument map.
- LLM-driven questioning: OpenAI async client with safe rule-based fallback to keep the system functional without credentials.
- REST API: start session, submit turns, fetch summary.
- Frontend: clean chat UI with reasoning trace and fallacy list; summary view.

## Run (no external deps required)
1. Ensure Python 3 is available (system python3).
2. Install dependencies locally (no venv assumed in this environment):
   ```bash
   python3 -m pip install --user fastapi==0.115.0 uvicorn==0.30.6 pydantic==2.9.2 starlette==0.39.2 python-dotenv==1.0.1 openai==1.52.2
   ```
3. Start the server:
   ```bash
   PYTHONPATH=backend uvicorn app.main:app --app-dir backend --host 0.0.0.0 --port 8000
   ```
4. Open the app in your browser:
   - http://localhost:8000/

## Environment (optional)
- To enable LLM questions, set `OPENAI_API_KEY` in your environment. Without it, the tutor will use the rule-based generator.

## VS Code launch.json (optional)
Create `.vscode/launch.json` for one-click run:
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "FastAPI: Uvicorn",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "justMyCode": true,
      "args": ["app.main:app", "--app-dir", "backend", "--host", "0.0.0.0", "--port", "8000"],
      "env": { "PYTHONPATH": "backend" }
    }
  ]
}
```

## Notes
- The system intentionally avoids providing direct answers; it focuses on question quality and argument deconstruction.
- The in-memory store is for demo purposes; swap with a DB for persistence.
