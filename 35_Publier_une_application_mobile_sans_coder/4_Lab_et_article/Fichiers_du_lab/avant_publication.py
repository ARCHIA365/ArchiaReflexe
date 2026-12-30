"""Contrôle un projet Expo avant l'envoi aux magasins d'applications.
Usage : python avant_publication.py dossier"""
import json
import pathlib
import re
import sys

d = pathlib.Path(sys.argv[1])
app = json.loads((d / "app.json").read_text(encoding="utf-8"))["expo"]
alertes = []
if "exemple" in app.get("ios", {}).get("bundleIdentifier", "exemple"):
    alertes.append("identifiant iOS absent ou encore en exemple")
for cle, texte in app.get("ios", {}).get("infoPlist", {}).items():
    if cle.endswith("UsageDescription") and len(texte) < 25:
        alertes.append(f"{cle} : explication trop courte pour l'utilisateur")
tout = ""
for f in d.rglob("*"):
    if f.is_file() and "node_modules" not in f.parts and f.suffix in {".js", ".jsx", ".ts", ".tsx", ".json"}:
        contenu = f.read_text(encoding="utf-8", errors="ignore")
        tout += contenu.lower()
        for m in re.finditer(r"""(?:api_?key|secret|token)\w*["']?\s*[:=]\s*["'][^"']{12,}""", contenu, re.I):
            alertes.append(f"secret possible dans {f.name}, ligne {contenu[:m.start()].count(chr(10)) + 1}")
if "confidentialite" not in tout:
    alertes.append("lien vers la politique de confidentialité introuvable")
if ("creercompte" in tout or "signup" in tout) and "supprimercompte" not in tout:
    alertes.append("création de compte sans suppression de compte")
for a in alertes:
    print("À corriger :", a)
print(f"{len(alertes)} point(s) à corriger avant l'envoi.")
