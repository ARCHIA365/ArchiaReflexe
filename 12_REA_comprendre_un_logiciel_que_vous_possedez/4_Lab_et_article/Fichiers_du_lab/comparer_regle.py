"""Compare la règle reconstituée avec l'application d'origine sur plusieurs cas."""
import os
import subprocess
import sys


def remise_reconstituee(sessions, montant):
    if sessions >= 10:
        return montant * 0.15
    if sessions >= 5:
        return montant * 0.08
    return 0


code = (
    "import { preparerDevis } from './devis_livre/dist/devis.js';"
    "console.log('RESULTAT ' + preparerDevis('TEST', Number(process.env.S), 300).total)"
)
echecs = 0
for sessions in (1, 4, 5, 6, 9, 10, 20):
    sortie = subprocess.run(["node", "--input-type=module", "-e", code], capture_output=True, text=True, encoding="utf-8", env={**os.environ, "S": str(sessions)})
    ligne = [l for l in sortie.stdout.splitlines() if l.startswith("RESULTAT")]
    if not ligne:
        sys.exit("L'application n'a pas répondu : " + sortie.stderr[:300])
    origine = float(ligne[0].split()[1])
    montant = sessions * 300
    calcul = montant - remise_reconstituee(sessions, montant)
    correct = abs(origine - calcul) < 0.01
    echecs += not correct
    print(f"{sessions:>2} sessions : origine {origine:>7.2f}, règle {calcul:>7.2f}  {'OK' if correct else 'ÉCART'}")
print("Règle confirmée sur ces cas." if not echecs else f"{echecs} écart(s) à expliquer.")
