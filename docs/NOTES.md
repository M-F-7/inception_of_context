# Journal de décisions (base du README et préparation de la défense)

Pour chaque décision : **problème → choix → alternatives écartées → pourquoi**.
Après chaque partie, savoir expliquer le flux en une minute, sans notes.

## P1 : Indexation
- Chunking (ast, regex en fallback, config) :
- Id de chunk stable :
- Détection des changements (hash) :
- Watcher (inotify ou polling, debounce) :
- Exclusions (et pourquoi le store Chroma est hors de la cible) :

## P2 : API et RAG
- Prompt et format des chunks envoyés au modèle :
- Anti-hallucination (« la fonction X existe-t-elle ? ») :
- BM25 en re-ranking :

## P3 : Patch loop
- Prompt du coder model, parsing du JSON :
- Chaque sanity check et le mode d'échec qu'il bloque :
- Atomicité (.ioc.tmp + os.replace) et rollback exact :

## Scénarios de démo
1. Modifier `demo/inventory/store.py` → l'Overview montre le reindex d'un seul fichier.
2. Supprimer un fichier → ses chunks disparaissent.
3. « Is there a function called `restock`? » → non, sans hallucination.
4. Intention « add a method `restock(sku, quantity)` to Inventory » → patch validé.
5. Intention impossible ou cassante → 3 essais puis rollback exact.
