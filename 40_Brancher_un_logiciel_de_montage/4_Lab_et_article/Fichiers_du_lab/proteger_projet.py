"""Copie un projet, puis vérifie que l'original n'a pas changé.
Usage : python proteger_projet.py copier projet copie
        python proteger_projet.py verifier projet"""
import hashlib
import json
import pathlib
import shutil
import sys

action, projet = sys.argv[1], pathlib.Path(sys.argv[2])
temoin = projet.parent / f"{projet.name}_empreintes.json"
def empreintes():
    return {str(f.relative_to(projet)): hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(projet.rglob("*")) if f.is_file()}
if action == "copier":
    copie = pathlib.Path(sys.argv[3])
    if copie.exists():
        sys.exit("La copie existe déjà. Choisissez un autre nom.")
    shutil.copytree(projet, copie)
    temoin.write_text(json.dumps(empreintes(), indent=1), encoding="utf-8")
    print(f"Copie créée : {copie}. Travaillez uniquement dans la copie.")
else:
    avant, apres = json.loads(temoin.read_text(encoding="utf-8")), empreintes()
    ecarts = sorted(k for k in avant.keys() | apres.keys() if avant.get(k) != apres.get(k))
    print("Original intact." if not ecarts else "Original modifié : " + ", ".join(ecarts))
