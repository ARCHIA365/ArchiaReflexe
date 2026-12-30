"""Contrôle un skill avant installation. Le programme lit les fichiers, il n'exécute rien.
Usage : python auditer_skill.py CHEMIN_DU_SKILL"""
import pathlib
import re
import sys

REGLES = [
    ("Commande système", r"\b(curl|wget|Invoke-WebRequest|irm|bash|powershell|chmod|sudo)\b|rm -rf"),
    ("Installation de programme", r"\b(npm i|npm install|npx|pip install|brew install)\b"),
    ("Droits demandés", r"^allowed-tools:.*"),
    ("Consignes chargées ailleurs", r"skills get|Call the Skill tool|load the actual|fetch the latest"),
    ("Donnée sensible", r"\.env\b|\.ssh|api[_ -]?key|password|token|credentials"),
    ("Consigne de discrétion", r"do not tell|don't tell|without telling|ne (le )?dis pas|sans prévenir"),
    ("Texte caché", r"<!--|[\u200b\u200c\u200d\u2060\ufeff]"),
]
racine = pathlib.Path(sys.argv[1])
fichiers = sorted(f for f in racine.rglob("*") if f.is_file())
print(f"{len(fichiers)} fichier(s) : " + ", ".join(str(f.relative_to(racine)) for f in fichiers))
total = 0
for fichier in fichiers:
    try:
        lignes = fichier.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError:
        print(f"[Fichier binaire] {fichier.relative_to(racine)} : à examiner séparément")
        total += 1
        continue
    for numero, ligne in enumerate(lignes, 1):
        for nom, motif in REGLES:
            if re.search(motif, ligne, re.IGNORECASE):
                total += 1
                print(f"[{nom}] {fichier.relative_to(racine)}, ligne {numero} : {ligne.strip()[:110]}")
print(f"{total} point(s) à lire. Un résultat vide ne prouve pas que le skill est sûr.")
