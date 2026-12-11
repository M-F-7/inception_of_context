"""Format de patch imposé : JSON structuré, jamais un diff."""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel


class FileChange(BaseModel):
    path: str                                   # relatif à la cible
    op: Literal["create", "modify", "delete"]
    content: str = ""                           # fichier COMPLET après modification


class Patch(BaseModel):
    summary: str
    files: list[FileChange]


def parse_patch(raw: str) -> Patch:
    """TODO : sortie LLM -> Patch. Les modèles 3B entourent parfois le JSON de ```json ...```
    ou de texte : nettoie, puis Patch.model_validate_json. Lève une erreur claire sinon."""
    raise NotImplementedError
