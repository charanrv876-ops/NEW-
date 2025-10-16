from __future__ import annotations

from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from starlette.staticfiles import StaticFiles

from .core.config import settings
from .routers import health, dialogue, summary


def create_app() -> FastAPI:
    app = FastAPI(title="Socratic Dialogue Tutor", version="0.1.0")

    # CORS for development
    allow_origins = settings.allow_origins
    allow_credentials = True
    if allow_origins == ["*"] or (len(allow_origins) == 1 and allow_origins[0].strip() == "*"):
        # Starlette disallows credentials with wildcard origins
        allow_credentials = False
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allow_origins,
        allow_credentials=allow_credentials,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routers
    app.include_router(health.router, prefix="/api")
    app.include_router(dialogue.router, prefix="/api/dialogue")
    app.include_router(summary.router, prefix="/api/dialogue")

    # Static frontend
    # main.py -> app (0) -> backend (1) -> workspace (2)
    root_dir = Path(__file__).resolve().parents[2]
    frontend_dir = Path(settings.frontend_dir) if settings.frontend_dir else (root_dir / "frontend")
    frontend_dir = frontend_dir.resolve()
    if frontend_dir.exists():
        app.mount("/static", StaticFiles(directory=str(frontend_dir)), name="static")

        @app.get("/")
        def root_index():
            index_path = frontend_dir / "index.html"
            return FileResponse(str(index_path))

    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)
