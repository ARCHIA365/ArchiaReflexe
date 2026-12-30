"""Recherche dans votre projet les éléments qui appartiennent à un autre logiciel.
Usage : python controler_marque.py dossier interdits.txt"""
import pathlib
import sys

interdits = [l.strip().lower() for l in open(sys.argv[2], encoding="utf-8") if l.strip()]
alertes = 0
for f in sorted(pathlib.Path(sys.argv[1]).rglob("*")):
    if f.is_file() and f.suffix in {".html", ".css", ".js", ".py", ".md", ".json", ".txt", ".svg"}:
        for n, ligne in enumerate(f.read_text(encoding="utf-8", errors="ignore").splitlines(), 1):
            for mot in interdits:
                if mot in ligne.lower():
                    alertes += 1
                    print(f"{f.name}, ligne {n} : « {mot} »")
print(f"{alertes} élément(s) à remplacer.")
