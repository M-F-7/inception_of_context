"""Sanity checks avant toute écriture disque : ce sont des refus durs, pas des warnings."""
from __future__ import annotations

from pathlib import Path

from .patch import Patch

MAX_FILES = 3
MAX_SHRINK = 0.60
RETRIEVAL_MARKERS: list[str] = []   # TODO : les marqueurs que TON prompt met autour des chunks
PLACEHOLDERS = {"", "None", "null"}


def check(patch: Patch, root: Path) -> list[str]:
    """Renvoie la liste des raisons de refus (vide = OK).

    TODO, une règle par fonction pour pouvoir la montrer en défense :
      [ ] marqueurs de retrieval dans un content
      [ ] create sur un fichier qui existe déjà
      [ ] fichier non vide remplacé par "", "None" ou "null"
      [ ] fonction dont le corps n'est qu'un stub (pass, ..., return None) -> via ast
      [ ] fichier existant réduit de plus de 60 %
      [ ] plus de 3 fichiers touchés
      (bonus de robustesse : chemin hors de la cible, "../", chemin absolu)
    """
    raise NotImplementedError
