"""Rapproche un relevé bancaire et un journal comptable, sans IA.
Usage : python rapprocher.py banque.csv journal.csv"""
import csv
import sys
from datetime import date
from decimal import Decimal

lire = lambda p: list(csv.DictReader(open(p, encoding="utf-8-sig"), delimiter=";"))
banque, journal = lire(sys.argv[1]), lire(sys.argv[2])
montant = lambda l: Decimal(l["montant"].replace(" ", "").replace(",", "."))
jour = lambda l: date.fromisoformat(l["date"])
restants, rapproches = list(journal), 0
for b in banque:
    choix = [j for j in restants if montant(j) == montant(b) and abs((jour(j) - jour(b)).days) <= 5]
    if len(choix) == 1:
        restants.remove(choix[0])
        rapproches += 1
    elif choix:
        print(f"À DÉCIDER : {b['date']} {b['libelle']} {b['montant']} ({len(choix)} écritures possibles)")
    else:
        print(f"SANS ÉCRITURE : {b['date']} {b['libelle']} {b['montant']}")
for j in restants:
    print(f"SANS MOUVEMENT BANCAIRE : {j['date']} {j['libelle']} {j['montant']}")
ecart = sum(map(montant, banque)) - sum(map(montant, journal))
print(f"{rapproches} ligne(s) rapprochée(s). Écart total : {ecart:.2f} €".replace(".", ",", 0))
