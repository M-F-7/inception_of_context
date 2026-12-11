"""Indexeur.

    python -m p1.index /target            # indexation (incrémentale)
    python -m p1.index /target --watch    # + watch mode
"""
from __future__ import annotations

import argparse
from collections.abc import Iterator
from pathlib import Path

from . import settings


def is_binary(path: Path) -> bool:
    """TODO : vrai si un octet nul apparaît dans les premiers Ko."""
    raise NotImplementedError


def should_skip(path: Path, root: Path) -> bool:
    """TODO : SKIP_DIRS, dossiers cachés, binaires, et le dossier Chroma s'il est sous root."""
    raise NotImplementedError


def iter_source_files(root: Path) -> Iterator[Path]:
    """TODO : parcourt root en appliquant should_skip."""
    raise NotImplementedError


def index_file(path: Path, root: Path) -> dict:
    """Réindexe UN fichier, de façon incrémentale.

    TODO :
      1. lire, chunk_file()
      2. comparer aux hashes stockés (store.stored_hashes)
      3. upsert des chunks nouveaux ou modifiés, delete des chunks disparus
      4. renvoyer un résumé {added, updated, removed} pour le flux d'activité
    """
    raise NotImplementedError


def full_index(root: Path) -> dict:
    """Passe complète mais incrémentale : index_file sur chaque fichier,
    puis suppression des fichiers présents en base mais plus sur disque."""
    raise NotImplementedError


def main() -> None:
    parser = argparse.ArgumentParser(description="IoC indexer")
    parser.add_argument("target", nargs="?", default=str(settings.TARGET_DIR))
    parser.add_argument("--watch", action="store_true")
    args = parser.parse_args()
    root = Path(args.target).resolve()

    print(full_index(root))
    if args.watch:
        from .watcher import watch
        watch(root)


if __name__ == "__main__":
    main()
