"""/ask : retrieve puis generate. Noté sur la véracité, pas sur l'éloquence."""
from __future__ import annotations


def known_symbols() -> dict[str, list[str]]:
    """{path: [noms de fonctions/classes]} lu depuis les métadonnées de l'index.

    C'est ce que l'index sait AVEC CERTITUDE. Utilise-le avant le LLM.
    """
    raise NotImplementedError


def try_resolve_without_llm(question: str) -> dict | None:
    """Questions pièges du sujet :
        "is there a function called X?"
        "what functions exist in this file?"
    TODO : les détecter et y répondre depuis known_symbols(), ou injecter la liste exacte
    dans le prompt pour que le modèle n'ait rien à inventer.
    """
    raise NotImplementedError


def answer(question: str, k: int = 5) -> dict:
    """TODO : retrieve -> prompt avec les chunks (et leurs chemins) -> llm.generate(QA_MODEL)
    Renvoie {answer, chunks}."""
    raise NotImplementedError
