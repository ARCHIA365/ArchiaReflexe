"""Seuil simple entre achat et location. Ignore électricité, maintenance et revente."""
import sys

achat, location, heures = (float(x.replace(",", ".")) for x in sys.argv[1:4])
seuil = achat / location
print(f"Seuil : {seuil:.0f} heures de location")
print(f"Au rythme de {heures:g} h par semaine : {seuil / heures / 52:.1f} ans")
