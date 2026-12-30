"""Contrôle les connecteurs déclarés dans un fichier .mcp.json, sans les lancer.
Usage : python auditer_connecteurs.py exemple.mcp.json"""
import json
import re
import sys

alertes = 0
for nom, c in json.load(open(sys.argv[1], encoding="utf-8"))["mcpServers"].items():
    notes = []
    texte = " ".join([c.get("command", "")] + c.get("args", []))
    if c.get("url"):
        notes.append("service distant : vos demandes sortent du poste")
        if not c["url"].startswith("https://"):
            notes.append("adresse non chiffrée")
    if re.search(r"\bnpx\b|\buvx\b", texte) and (re.search(r"@latest\b", texte) or not re.search(r"@\d", texte)):
        notes.append("version non figée")
    for zone in ("env", "headers"):
        for cle, valeur in c.get(zone, {}).items():
            if re.search(r"key|token|secret|authorization", cle, re.I) and "${" not in str(valeur):
                notes.append(f"secret écrit en clair : {cle}")
    alertes += len(notes)
    print(f"{nom}\n" + "".join(f"  - {n}\n" for n in notes or ["aucune alerte"]), end="")
print(f"{alertes} point(s) à examiner.")
