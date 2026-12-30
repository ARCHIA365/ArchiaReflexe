"""Estimation simple : temps de lecture des experts selon leur emplacement.
Usage : python paliers.py TAILLE_GO PART_ACTIVE_POURCENT DEBIT_RAM DEBIT_SSD
Les débits sont en Go par seconde. Le calcul ignore le temps de calcul
et le préchargement : il donne un ordre de grandeur, pas une vitesse réelle."""
import sys

taille, part, ram, ssd = (float(v.replace(",", ".")) for v in sys.argv[1:5])
actif = taille * part / 100
print(f"Données utiles par fragment de texte : {actif:.1f} Go")
print(f"{'Déjà en mémoire vive':>22} | {'Temps de lecture':>16}")
for en_ram in (0, 50, 80, 95, 100):
    temps = actif * (en_ram / 100 / ram + (1 - en_ram / 100) / ssd)
    print(f"{en_ram:>20} % | {temps:>14.2f} s")
