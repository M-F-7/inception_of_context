"""Boucle generate -> sanity -> apply -> validate, avec 3 essais max et rollback."""
from __future__ import annotations

from dataclasses import dataclass, field

MAX_ITERATIONS = 3


@dataclass
class Attempt:
    n: int
    raw_output: str = ""
    patch: dict | None = None
    sanity_errors: list[str] = field(default_factory=list)
    applied: bool = False
    validation_ok: bool | None = None
    validation_log: str = ""


def run(intent: str, k: int = 5) -> dict:
    """TODO :
        retrieve(intent) -> contexte
        pour n in 1..3 :
            prompt (intent + contexte + erreurs de l'essai précédent) -> llm.generate(CODER_MODEL, json_mode=True)
            parse_patch -> sanity.check   (refus => nouvel essai, rien n'est écrit)
            snapshot -> apply_atomic -> run_validation
            vert : succès, on garde
            rouge : rollback(snapshot), on renvoie le log au modèle
        après 3 échecs : état exact d'avant l'appel
    Renvoie {status: "applied" | "rolled_back", attempts: [...], patch}
    """
    raise NotImplementedError
