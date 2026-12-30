"""Affiche en clair un rapport produit par : rea audit-release-exposure DOSSIER --json
Usage : python lire_audit.py rapport.json"""
import json
import sys

ETATS = {"exposed": "EXPOSÉ", "not_observed": "Rien vu", "unknown": "Inconnu", "not_assessed": "Non contrôlé"}


def lire(chemin):
    brut = open(chemin, "rb").read()
    codage = "utf-16" if brut[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig"
    return json.loads(brut.decode(codage))


for controle in lire(sys.argv[1])["normalized_result"]["checks"]:
    etat = ETATS.get(controle["status"], controle["status"])
    gravite = f" (gravité : {controle['severity']})" if controle["severity"] else ""
    print(f"{etat:13} {controle['id']}{gravite}")
