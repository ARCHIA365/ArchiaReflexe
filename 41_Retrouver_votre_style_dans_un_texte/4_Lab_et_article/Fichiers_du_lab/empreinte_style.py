"""Compare le style de deux textes avec des mesures simples.
Usage : python empreinte_style.py mes_textes.txt texte_assiste.txt"""
import re
import sys

LIAISONS = ("de plus", "en outre", "par ailleurs", "il est important de", "en conclusion", "dans un monde", "notamment")
def mesurer(chemin):
    t = open(chemin, encoding="utf-8").read()
    phrases = [p for p in re.split(r"[.!?]+\s", t + " ") if p.strip()]
    mots = re.findall(r"[\w'’-]+", t.lower())
    return {
        "Mots par phrase": len(mots) / len(phrases),
        "Questions pour 10 phrases": 10 * t.count("?") / len(phrases),
        "Formules toutes faites": sum(t.lower().count(l) for l in LIAISONS),
        "Tirets longs": t.count("\u2014"),
    }
a, b = mesurer(sys.argv[1]), mesurer(sys.argv[2])
print(f"{'Mesure':<28}{'Vos textes':>12}{'Texte assisté':>16}")
for k in a:
    print(f"{k:<28}{a[k]:>12.1f}{b[k]:>16.1f}")
