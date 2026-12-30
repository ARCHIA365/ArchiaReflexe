"""Contrôle un tableau de pièces selon les règles de VOTRE projet.
Usage : python controler_plan.py pieces.csv regles_projet.json"""
import csv
import json
import sys

r = json.load(open(sys.argv[2], encoding="utf-8"))
pieces = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"), delimiter=";"))
nb = lambda v: float(v.replace(",", "."))
alertes, total = 0, 0.0
for p in pieces:
    surface = nb(p["longueur_m"]) * nb(p["largeur_m"])
    total += surface
    mini = r["surface_minimale_m2"].get(p["type"])
    pb = []
    if mini and surface < mini:
        pb.append(f"surface {surface:.1f} m², minimum du projet {mini} m²")
    if nb(p["porte_cm"]) < r["porte_minimale_cm"]:
        pb.append(f"porte {p['porte_cm']} cm, minimum du projet {r['porte_minimale_cm']} cm")
    if p["type"] in r["fenetre_demandee"] and p["fenetre"] != "oui":
        pb.append("fenêtre absente")
    for x in pb:
        alertes += 1
        print(f"{p['piece']} : {x}")
ecart = total - r["surface_annoncee_m2"]
print(f"Surface calculée : {total:.1f} m². Écart avec l'annonce : {ecart:+.1f} m².")
print(f"{alertes} alerte(s). Ce contrôle ne remplace pas la validation d'un professionnel.")
