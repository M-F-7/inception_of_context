"""Client minimal pour Ollama (local uniquement : un LLM distant = 0)."""
from __future__ import annotations

import httpx

from p1 import settings


def generate(model: str, prompt: str, system: str | None = None,
             json_mode: bool = False, temperature: float = 0.1, timeout: float = 300) -> str:
    payload: dict = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": temperature},
    }
    if system:
        payload["system"] = system
    if json_mode:
        payload["format"] = "json"  # Ollama contraint la sortie à du JSON valide
    r = httpx.post(f"{settings.OLLAMA_HOST}/api/generate", json=payload, timeout=timeout)
    r.raise_for_status()
    return r.json()["response"]
