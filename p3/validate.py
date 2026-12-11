"""Commande de validation, configurée dans <cible>/ioc.config.yml."""
from __future__ import annotations

from pathlib import Path

import yaml


def load_config(root: Path) -> dict:
    return yaml.safe_load((root / "ioc.config.yml").read_text()) or {}


def run_validation(root: Path, files: list[str]) -> tuple[bool, str]:
    """TODO : remplacer {files} dans validation.command, lancer avec subprocess (cwd=root, timeout),
    renvoyer (succès, log stdout+stderr) ; le log repart vers le modèle à l'essai suivant."""
    raise NotImplementedError
