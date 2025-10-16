# NEW-
AI-Powered Socratic Dialogue Tutor
=================================

Run locally
----------

1) Create a virtual environment and install deps

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
```

2) Set environment (optional)

Copy `.env.example` to `.env` at repo root and set `OPENAI_API_KEY` if you want LLM mode. Without a key, the app uses a heuristic fallback.

3) Start server

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

4) Open the app

Visit `http://localhost:8000/` in your browser.

Project structure
-----------------

```
backend/
  app/
    core/        # config
    models/      # pydantic schemas
    routers/     # FastAPI routes (health, dialogue, summary)
    services/    # LLM + reasoning logic
    main.py      # FastAPI app factory
  requirements.txt
  pyproject.toml
frontend/
  index.html
  app.js
  styles.css
```

API
---

- POST `/api/dialogue/turn` → generates next Socratic question + reasoning trace
- POST `/api/dialogue/summary` → summarizes dialogue with highlights and growth areas

