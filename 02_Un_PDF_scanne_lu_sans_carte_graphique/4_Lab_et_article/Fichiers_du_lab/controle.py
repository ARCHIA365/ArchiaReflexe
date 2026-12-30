import re, sys

texte = open(sys.argv[1], encoding="utf-8").read()

def euros(s):
    return round(float(re.sub(r"[\s\u00a0\u202f]", "", s).replace(",", ".")), 2)

lignes = [(int(q), euros(p), euros(m)) for q, p, m in re.findall(
    r"\s(\d+)\s{2,}([\d\s]+,\d{2}) €\s+([\d\s]+,\d{2}) €", texte)]

def total(nom):
    return euros(re.search(nom + r"\s+([\d\s]+,\d{2}) €", texte).group(1))

ht, tva, ttc = total("Total HT"), total("TVA 20 %"), total("Total TTC")
ok = (len(lignes) > 0
      and all(abs(q * p - m) < 0.01 for q, p, m in lignes)
      and abs(sum(m for *_, m in lignes) - ht) < 0.01
      and abs(ht * 0.2 - tva) < 0.01
      and abs(ht + tva - ttc) < 0.01)

print(len(lignes), "lignes, HT", ht, "TVA", tva, "TTC", ttc)
print("Contrôle OK" if ok else "À relire par une personne")
sys.exit(not ok)
