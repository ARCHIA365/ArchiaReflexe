"""Compare Obscura et Chrome sur les pages du lab. Démarrage compris."""
import statistics
import subprocess
import sys
import time

obscura, chrome = sys.argv[1], sys.argv[2]
base = "http://127.0.0.1:8099/"

def mesurer(commande):
    debut = time.perf_counter()
    resultat = subprocess.run(commande, capture_output=True, text=True, encoding="utf-8", errors="replace")
    duree = (time.perf_counter() - debut) * 1000
    return duree, "Gouvernance" in (resultat.stdout or "")

for page in ("statique.html", "dynamique.html"):
    outils = {
        "Obscura": [obscura, "fetch", "--allow-private-network", base + page, "--dump", "html"],
        "Chrome": [chrome, "--headless", "--virtual-time-budget=2000", "--dump-dom", base + page],
    }
    for nom, commande in outils.items():
        mesurer(commande)
        essais = [mesurer(commande) for _ in range(15)]
        contenu = "contenu présent" if all(ok for _, ok in essais) else "CONTENU ABSENT"
        print(f"{page:15} {nom:8} {statistics.median(d for d, _ in essais):6.0f} ms  {contenu}")
