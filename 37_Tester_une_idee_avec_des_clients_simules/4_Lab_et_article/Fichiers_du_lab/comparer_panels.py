"""Compare des clients simulés et de vrais entretiens.
Usage : python comparer_panels.py reponses.csv"""
import collections
import csv
import sys

lignes = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"), delimiter=";"))
panels = {t: [l for l in lignes if l["type"] == t] for t in ("simulé", "réel")}
objections = {t: collections.Counter(l["objection"] for l in p) for t, p in panels.items()}
for t, p in panels.items():
    oui = sum(l["achat"] == "oui" for l in p)
    print(f"Panel {t} : {oui} achat(s) sur {len(p)}. Objections : " + ", ".join(f"{o} ({n})" for o, n in objections[t].most_common()))
nouvelles = set(objections["réel"]) - set(objections["simulé"])
print("Objections oubliées par la simulation :", ", ".join(sorted(nouvelles)) or "aucune")
