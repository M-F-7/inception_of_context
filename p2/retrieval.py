"""Retrieval : top-k chunks pour une intention, avec score de similarité."""
from __future__ import annotations


def retrieve(intent: str, k: int = 5) -> list[dict]:
    """TODO :
      - collection.query(query_texts=[intent], n_results=...)
      - score = 1 - distance (espace cosine)
      - renvoyer [{id, path, name, kind, start_line, end_line, score, text}]
    """
    raise NotImplementedError


def bm25_rerank(intent: str, candidates: list[dict], k: int) -> list[dict]:
    """Re-ranking lexical (rank_bm25) : rattrape les identifiants exacts ("where is authenticate used?").

    Chroma reste le store canonique, BM25 n'est qu'un re-ranker.
    TODO : index BM25 en mémoire sur les documents Chroma, reconstruit quand l'index change.
    """
    raise NotImplementedError
