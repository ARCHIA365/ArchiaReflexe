"""Barre d'état pour Claude Code. Lit les données de session et affiche une ligne."""
import json
import sys

d = json.load(sys.stdin)
lire = lambda *c: __import__("functools").reduce(lambda x, k: (x or {}).get(k), c, d)
morceaux = [lire("model", "display_name") or "modèle inconnu"]
contexte = lire("context_window", "used_percentage")
if contexte is not None:
    morceaux.append(f"contexte {contexte:.0f} %" + (" À RÉDUIRE" if contexte >= 70 else ""))
cout = lire("cost", "total_cost_usd")
if cout is not None:
    morceaux.append(f"coût estimé {cout:.2f} $")
cinq = lire("rate_limits", "five_hour", "used_percentage")
if cinq is not None:
    morceaux.append(f"limite 5 h {cinq:.0f} %")
sys.stdout.reconfigure(encoding="utf-8")
print(" | ".join(morceaux))
