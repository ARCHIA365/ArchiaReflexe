"""Liste les éléments ajoutés au CV et absents de l'original.
Usage : python comparer_cv.py cv_original.txt cv_adapte.txt"""
import re
import sys
import unicodedata

VIDES = set("a au aux avec ce ces dans de des du en et la le les leur l d un une pour par sur the ou qui que son sa ses mon ma mes plus".split())

def simple(mot):
    mot = unicodedata.normalize("NFD", mot.lower())
    return "".join(c for c in mot if unicodedata.category(c) != "Mn").rstrip("s")

def mots(ligne):
    return [m for m in re.findall(r"[\w+#.-]*\w[+#]*", ligne.replace("’", "'").replace("'", " "))]

original = open(sys.argv[1], encoding="utf-8").read()
connus = {simple(m) for m in mots(original)}
total = 0
for numero, ligne in enumerate(open(sys.argv[2], encoding="utf-8"), 1):
    ajouts = [m for m in mots(ligne) if simple(m) not in connus and m.lower() not in VIDES]
    if ajouts:
        total += 1
        chiffre = " [CHIFFRE]" if any(re.search(r"\d", m) for m in ajouts) else ""
        print(f"Ligne {numero}{chiffre} : {ligne.strip()}\n    à justifier : {', '.join(ajouts)}")
print(f"{total} ligne(s) à vérifier. Un mot déjà présent peut aussi être utilisé dans un sens faux.")
