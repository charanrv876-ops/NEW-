from __future__ import annotations

import os
from typing import List
from pydantic import BaseModel


class Settings(BaseModel):
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")
    frontend_dir: str | None = os.getenv("FRONTEND_DIR")
    allow_origins: List[str] = os.getenv("ALLOW_ORIGINS", "*").split(",")
    default_topic: str = os.getenv("DEFAULT_TOPIC", "What is justice?")


settings = Settings()
