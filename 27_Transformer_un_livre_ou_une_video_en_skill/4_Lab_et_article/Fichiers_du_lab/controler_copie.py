"""Repère les passages identiques entre une source et un skill.
Usage : python controler_copie.py source.txt SKILL.md [nombre_de_mots]"""
import re
import sys

mots = lambda t: re.findall(r"\w+", t.lower().replace("’", "'"))
source, skill = (mots(open(p, encoding="utf-8").read()) for p in sys.argv[1:3])
n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
connus = {tuple(source[i:i + n]) for i in range(len(source) - n + 1)}
passages, i = [], 0
while i <= len(skill) - n:
    if tuple(skill[i:i + n]) in connus:
        j = i + n
        while j < len(skill) and tuple(skill[j - n + 1:j + 1]) in connus:
            j += 1
        passages.append(" ".join(skill[i:j]))
        i = j
    else:
        i += 1
copies = sum(len(p.split()) for p in passages)
for p in passages:
    print(f"PASSAGE COPIÉ ({len(p.split())} mots) : {p}")
print(f"{len(passages)} passage(s) identique(s), {copies / max(len(skill), 1):.0%} du skill.")
