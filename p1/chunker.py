"""Découpage logique : un chunk par fonction, classe ou bloc de config.

Exigence P1 : un chunker à taille fixe ne passe pas.
"""
from __future__ import annotations

import ast
import hashlib
from dataclasses import dataclass


@dataclass
class Chunk:
    path: str          # relatif à TARGET_DIR
    kind: str          # "function" | "class" | "method" | "module" | "config" | "block"
    name: str          # ex. "Inventory.add" pour une méthode
    start_line: int
    end_line: int
    text: str

    @property
    def id(self) -> str:
        # TODO décision : un id basé sur start_line change dès qu'on ajoute une ligne au-dessus.
        # Un id basé sur (path, kind, name) est plus stable. À justifier dans docs/NOTES.md.
        return f"{self.path}::{self.name}::{self.start_line}"

    @property
    def hash(self) -> str:
        return hashlib.sha256(self.text.encode()).hexdigest()


def chunk_python(path: str, source: str) -> list[Chunk]:
    """Découpe via ast (lineno / end_lineno).

    TODO :
      - parcourir l'arbre : les méthodes imbriquées dans les classes (un regex ^def les rate)
      - inclure les décorateurs dans la plage (node.decorator_list)
      - FunctionDef, AsyncFunctionDef, ClassDef
      - décider du sort du code de niveau module (imports, constantes, if __name__ == ...)
      - SyntaxError -> return chunk_regex(path, source)
    """
    raise NotImplementedError


def chunk_regex(path: str, source: str) -> list[Chunk]:
    """Fallback pour les fichiers non Python ou les sources Python qui ne parsent pas."""
    raise NotImplementedError


def chunk_config(path: str, source: str) -> list[Chunk]:
    """YAML / TOML / JSON : un chunk par bloc de premier niveau."""
    raise NotImplementedError


def chunk_file(path: str, source: str) -> list[Chunk]:
    if path.endswith(".py"):
        return chunk_python(path, source)
    if path.endswith((".yml", ".yaml", ".toml", ".json")):
        return chunk_config(path, source)
    return chunk_regex(path, source)
