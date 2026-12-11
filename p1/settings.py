"""Réglages partagés par p1, p2 et p3, lus depuis l'environnement (voir docker-compose.yml)."""
import os
from pathlib import Path

TARGET_DIR = Path(os.getenv("TARGET_DIR", "./demo")).resolve()
CHROMA_DIR = Path(os.getenv("CHROMA_DIR", "./.chroma")).resolve()
COLLECTION = os.getenv("COLLECTION", "ioc")

EMBED_MODEL = "all-MiniLM-L6-v2"
OLLAMA_HOST = os.getenv("OLLAMA_HOST", "http://localhost:11434")
QA_MODEL = os.getenv("QA_MODEL", "qwen2.5:3b")
CODER_MODEL = os.getenv("CODER_MODEL", "qwen2.5-coder:3b")

# Exclusions imposées par le sujet (+ dossiers cachés et binaires, gérés dans index.py)
SKIP_DIRS = {"node_modules", ".git", "dist", "build", "venv", ".venv", "__pycache__"}
