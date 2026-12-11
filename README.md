# Inception-of-Context (IoC)

Assistant de code 100 % local : il indexe un projet (P1), répond à des questions dessus (P2), puis génère, applique et valide des patches avec rollback (P3).

## Lancer

```sh
cp .env.example .env    # optionnel : changer de modèles (3B max)
make up                 # Ollama + pull des modèles (la 1re fois) + API/watcher
open http://localhost:8000
```

| Commande | Effet |
|---|---|
| `make up` / `make down` | démarre / arrête la stack |
| `make logs` | suit les logs |
| `make index` | indexation manuelle de `demo/` |
| `make clean` | supprime l'index Chroma (garde les modèles) |
| `make fclean` | supprime tout, modèles compris |

Le premier `make up` télécharge environ 4 Go de modèles (`qwen2.5:3b`, `qwen2.5-coder:3b`) et le modèle d'embedding. Ensuite tout fonctionne hors ligne.

## Architecture

```
demo/  (cible, montée sur /target)
  │  événements fichiers (watchdog, fallback polling)
  ▼
p1  chunker (ast) → hash → ChromaDB (/data/chroma, hors de la cible)
  │
p2  FastAPI : /status /files /file /chunks /events(SSE) /context /ask
  │            retrieval Chroma + re-ranking BM25 → Ollama (qwen2.5:3b)
  ▼
p3  /patch : generate (qwen2.5-coder:3b, JSON) → sanity → apply atomique
             → validation (demo/ioc.config.yml) → 3 essais → rollback
```

| Dossier | Contenu |
|---|---|
| `p1/` | `chunker.py`, `store.py`, `index.py`, `watcher.py` |
| `p2/` | `api.py` (app FastAPI), `retrieval.py`, `qa.py`, `llm.py` |
| `p3/` | `patch.py`, `sanity.py`, `apply.py`, `validate.py`, `loop.py` |
| `demo/` | app cible : un module `inventory` (une classe, cinq méthodes) avec ses tests |
| `dashboard/` | onglets Overview / Ask & Retrieve / Patch Loop |

## Notes

- **Mac** : Ollama dans Docker tourne sur CPU. Pour le GPU (Metal), lance Ollama sur l'hôte et mets `OLLAMA_HOST=http://host.docker.internal:11434` dans le service `ioc` (retire alors `ollama` et `ollama-pull`).
- Les fichiers écrits par la patch loop appartiennent à ton UID (le build reçoit `HOST_UID`/`HOST_GID`).
- Ne jamais commiter : poids des modèles, modèle d'embedding, dossier Chroma (voir `.gitignore`).
