"""Compare deux séries de réponses sans savoir laquelle est laquelle.
Placez vos réponses dans sans_mot/1.txt, avec_mot/1.txt, etc.
Usage : python test_aveugle.py          (comparaison)
        python test_aveugle.py hasard 5  (résultats dus au hasard)"""
import math
import pathlib
import random
import sys

def hasard(n):
    print(f"Si les deux versions se valent, sur {n} comparaisons :")
    for k in range(n // 2 + 1, n + 1):
        p = 2 * sum(math.comb(n, i) for i in range(k, n + 1)) / 2 ** n
        print(f"  une version gagne au moins {k} fois : {min(p, 1):.1%}")

if len(sys.argv) > 2 and sys.argv[1] == "hasard":
    hasard(int(sys.argv[2]))
    sys.exit()

numeros = sorted(p.name for p in pathlib.Path("sans_mot").glob("*.txt") if (pathlib.Path("avec_mot") / p.name).exists())
if not numeros:
    sys.exit("Aucune paire de réponses trouvée.")
score = {"sans_mot": 0, "avec_mot": 0, "égalité": 0}
for nom in numeros:
    ordre = ["sans_mot", "avec_mot"]
    random.shuffle(ordre)
    for lettre, dossier in zip("AB", ordre):
        print(f"\n===== Question {nom[:-4]}, réponse {lettre} =====\n" + pathlib.Path(dossier, nom).read_text(encoding="utf-8"))
    choix = ""
    while choix not in ("A", "B", "E"):
        choix = input("\nLa plus utile ? A, B ou E pour égalité : ").strip().upper()
    score["égalité" if choix == "E" else ordre["AB".index(choix)]] += 1
print("\nRésultat :", ", ".join(f"{k} : {v}" for k, v in score.items()))
utiles = score["sans_mot"] + score["avec_mot"]
if utiles:
    hasard(utiles)
