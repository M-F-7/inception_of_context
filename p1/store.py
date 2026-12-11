"""Accès à ChromaDB. Un seul client par processus (exigence P2) : passe toujours par get_collection()."""
from __future__ import annotations

from functools import lru_cache

import chromadb
from chromadb.utils import embedding_functions

from . import settings
from .chunker import Chunk


@lru_cache(maxsize=1)
def get_collection():
    client = chromadb.PersistentClient(path=str(settings.CHROMA_DIR))
    # all-MiniLM-L6-v2 en ONNX (sans torch), téléchargé une fois dans ~/.cache/chroma puis hors ligne
    ef = embedding_functions.DefaultEmbeddingFunction()
    return client.get_or_create_collection(
        settings.COLLECTION,
        embedding_function=ef,
        metadata={"hnsw:space": "cosine"},
    )


def delete_file(path: str) -> None:
    """Supprime tous les chunks d'un fichier (fichier supprimé sur disque)."""
    get_collection().delete(where={"path": path})


def stored_hashes(path: str) -> dict[str, str]:
    """{chunk_id: hash} actuellement en base pour ce fichier.

    TODO : collection.get(where={"path": path}, include=["metadatas"])
    """
    raise NotImplementedError


def upsert_chunks(chunks: list[Chunk]) -> None:
    """Écrit les chunks : documents=text, metadatas={path, kind, name, start_line, end_line, hash}.

    TODO : collection.upsert(ids=..., documents=..., metadatas=...)
    """
    raise NotImplementedError
