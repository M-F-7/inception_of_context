"""API Architect (P2) qui porte aussi la patch loop (P3).

Lancée par : uvicorn p2.api:app
"""
from __future__ import annotations

from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

from p1 import settings
from p1.store import get_collection

DASHBOARD = Path(__file__).resolve().parent.parent / "dashboard" / "index.html"


@asynccontextmanager
async def lifespan(_app: FastAPI):
    get_collection()  # ouvre le client Chroma une seule fois pour tout le processus
    # TODO P1 : index initial (incrémental) puis watcher.start_in_background(settings.TARGET_DIR)
    yield
    # TODO : arrêt propre du watcher


app = FastAPI(title="Inception-of-Context", lifespan=lifespan)


def todo(part: str):
    raise HTTPException(status_code=501, detail=f"TODO {part}")


class ContextRequest(BaseModel):
    intent: str
    k: int = Field(5, ge=1, le=20)


class PatchRequest(BaseModel):
    intent: str
    k: int = Field(5, ge=1, le=20)


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(DASHBOARD)


@app.get("/status")
def status():
    return {
        "target": str(settings.TARGET_DIR),
        "chunks": get_collection().count(),
        "embedding_model": settings.EMBED_MODEL,
        "qa_model": settings.QA_MODEL,
        "coder_model": settings.CODER_MODEL,
    }


# ---------- P1 / P2 : état de l'index ----------
@app.get("/files")
def files():
    todo("P2 : liste des fichiers indexés + nombre de chunks par fichier")


@app.get("/file")
def file(path: str):
    todo("P2 : contenu d'un fichier + bornes de ses chunks")


@app.get("/chunks")
def chunks(offset: int = 0, limit: int = 50):
    todo("P2 : chunks paginés")


@app.get("/events")
def events():
    todo("P1/P2 : SSE à partir de p1.watcher.activity (StreamingResponse, text/event-stream)")


# ---------- P2 : retrieval et RAG ----------
@app.post("/context")
def context(req: ContextRequest):
    todo("P2 : p2.retrieval.retrieve")


@app.post("/ask")
def ask(req: ContextRequest):
    todo("P2 : p2.qa.answer")


# ---------- P3 : patch loop ----------
@app.post("/patch")
def patch(req: PatchRequest):
    todo("P3 : p3.loop.run")
