"""Compare le coût de coordination d'une équipe d'agents.
Usage : python calcul_equipe.py 1 3 10 72"""
import sys

CONTEXTE, TRAVAIL, RAPPORT = 8000, 12000, 1000  # jetons fictifs : à remplacer par vos mesures
print("Agents | Liaisons possibles | Jetons de coordination | Part de coordination")
for n in map(int, sys.argv[1:] or ["1", "3", "10", "72"]):
    liaisons = n * (n - 1) // 2
    coordination = 0 if n == 1 else n * (CONTEXTE + RAPPORT)
    total = CONTEXTE + TRAVAIL + coordination
    print(f"{n:>6} | {liaisons:>18} | {coordination:>22,} | {coordination / total:>19.0%}".replace(",", " "))
