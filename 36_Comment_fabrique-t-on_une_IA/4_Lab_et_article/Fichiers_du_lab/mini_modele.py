"""Un très petit modèle de langage : il apprend quel mot suit un autre mot.
Usage : python mini_modele.py corpus.txt le"""
import collections
import random
import re
import sys

texte = open(sys.argv[1], encoding="utf-8").read().lower()
mots = re.findall(r"\w+|[.]", texte)
suite = collections.defaultdict(collections.Counter)
for a, b in zip(mots, mots[1:]):
    suite[a][b] += 1
print(f"Apprentissage : {len(mots)} mots lus, {len(suite)} mots différents.")
depart = sys.argv[2].lower()
total = sum(suite[depart].values())
if not total:
    sys.exit("Mot inconnu : le modèle ne connaît que son corpus.")
print(f"Après « {depart} », le modèle propose :")
for mot, n in suite[depart].most_common(4):
    print(f"  {mot} : {n / total:.0%}")
random.seed(7)
phrase = [depart]
while phrase[-1] != "." and len(phrase) < 14:
    choix = suite[phrase[-1]]
    phrase.append(random.choices(list(choix), list(choix.values()))[0])
print("Phrase produite :", " ".join(phrase))
