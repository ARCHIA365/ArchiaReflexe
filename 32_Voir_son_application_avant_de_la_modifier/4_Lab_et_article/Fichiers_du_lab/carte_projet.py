"""Dessine les liens entre les fichiers Python et mesure l'effet d'un changement.
Usage : python carte_projet.py dossier [module_modifié]"""
import ast
import pathlib
import sys

fichiers = {f.stem: f for f in pathlib.Path(sys.argv[1]).glob("*.py")}
liens = {m: set() for m in fichiers}
for m, f in fichiers.items():
    for noeud in ast.walk(ast.parse(f.read_text(encoding="utf-8"))):
        noms = [a.name for a in noeud.names] if isinstance(noeud, ast.Import) else [noeud.module or ""] if isinstance(noeud, ast.ImportFrom) else []
        liens[m] |= {n.split(".")[0] for n in noms if n.split(".")[0] in fichiers}
print("```mermaid\nflowchart LR")
for m in sorted(liens):
    for cible in sorted(liens[m]):
        print(f"  {m} --> {cible}")
print("```")
if len(sys.argv) > 2:
    touches, pile = set(), [sys.argv[2]]
    while pile:
        actuel = pile.pop()
        for m in liens:
            if actuel in liens[m] and m not in touches:
                touches.add(m)
                pile.append(m)
    print(f"Modifier « {sys.argv[2]} » peut toucher : {', '.join(sorted(touches)) or 'aucun autre fichier'}")
