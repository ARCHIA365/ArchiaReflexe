"""Décide si une action proposée par une IA est autorisée, à confirmer ou refusée.
Usage : python garde_ecran.py regles.json actions.csv"""
import csv
import json
import sys

regles = json.load(open(sys.argv[1], encoding="utf-8"))
bilan = {"AUTORISER": 0, "CONFIRMER": 0, "REFUSER": 0}

def decider(a):
    texte = f"{a['action']} {a['cible']}".lower()
    if any(m in texte for m in regles["mots_refuses"]):
        return "REFUSER"
    if a["application"] not in regles["applications_autorisees"]:
        return "REFUSER"
    if any(m in texte for m in regles["mots_a_confirmer"]):
        return "CONFIRMER"
    return "AUTORISER"

for a in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig"), delimiter=";"):
    d = decider(a)
    bilan[d] += 1
    print(f"{d:<10} {a['application']} : {a['action']} {a['cible']}")
print("\nBilan :", ", ".join(f"{k} {v}" for k, v in bilan.items()))
