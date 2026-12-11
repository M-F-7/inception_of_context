"""Watch mode : réagit aux événements du système de fichiers et maintient l'index à jour.

Pièges cités par le sujet :
  - inotify perd des événements sur les bind mounts Docker (btrfs, overlay) -> fallback en polling
  - le store Chroma ne doit jamais être surveillé (sinon le watcher réagit à ses propres écritures)
"""
from __future__ import annotations

import queue
from pathlib import Path

# Flux d'activité consommé par GET /events (SSE) et l'onglet Overview
activity: "queue.Queue[dict]" = queue.Queue(maxsize=1000)


def watch(root: Path, use_polling: bool | None = None) -> None:
    """TODO :
      - watchdog.observers.Observer, ou PollingObserver si use_polling / si inotify indisponible
      - handler : created/modified -> index_file ; deleted -> store.delete_file ; moved -> les deux
      - debounce : un éditeur peut écrire plusieurs fois le même fichier en 100 ms
      - pousser chaque changement dans `activity`
    """
    raise NotImplementedError


def start_in_background(root: Path):
    """TODO : lance watch() dans un thread daemon, appelé par le lifespan de p2.api."""
    raise NotImplementedError
