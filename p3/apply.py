"""Application atomique, snapshot et rollback exact."""
from __future__ import annotations

from pathlib import Path

from .patch import Patch

TMP_SUFFIX = ".ioc.tmp"


def snapshot(patch: Patch, root: Path) -> dict[str, bytes | None]:
    """TODO : contenu exact (bytes) de chaque fichier touché, None s'il n'existait pas."""
    raise NotImplementedError


def apply_atomic(patch: Patch, root: Path) -> None:
    """TODO :
      1. écrire chaque modification dans <fichier>.ioc.tmp
      2. seulement quand TOUS les .tmp sont prêts : os.replace -> cible (atomique sur un même volume)
      3. delete : à traiter dans la même phase
      4. en cas d'erreur au milieu : nettoyer les .tmp
    """
    raise NotImplementedError


def rollback(snap: dict[str, bytes | None], root: Path) -> None:
    """TODO : restaurer l'état exact (contenu ET existence des fichiers). Un rollback partiel ne passe pas."""
    raise NotImplementedError
