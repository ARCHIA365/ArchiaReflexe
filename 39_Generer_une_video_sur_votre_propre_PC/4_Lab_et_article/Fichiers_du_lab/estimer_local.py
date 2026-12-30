"""Estime le temps et l'électricité d'un essai vidéo sur votre poste.
Usage : python estimer_local.py minutes_par_essai essais puissance_watts prix_kwh"""
import sys

minutes, essais, watts, prix = (float(x.replace(",", ".")) for x in sys.argv[1:5])
heures = minutes * essais / 60
kwh = heures * watts / 1000
print(f"Temps de calcul : {heures:.1f} h")
print(f"Énergie : {kwh:.2f} kWh, soit {kwh * prix:.2f} €")
print("Ajoutez le prix du matériel et votre temps de contrôle.")
