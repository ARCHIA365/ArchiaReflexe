"""Liste les appels d'un fichier HAR et masque les données sensibles.
Usage : python inventaire_har.py capture.har"""
import json
import re
import sys
import urllib.parse

SENSIBLES = {"authorization", "cookie", "set-cookie", "x-api-key"}
vus, alertes = {}, 0
for e in json.load(open(sys.argv[1], encoding="utf-8"))["log"]["entries"]:
    q = e["request"]
    u = urllib.parse.urlparse(q["url"])
    chemin = re.sub(r"/\d+", "/{id}", u.path)
    secrets = sorted({h["name"].lower() for h in q["headers"]} & SENSIBLES)
    alertes += len(secrets)
    vus.setdefault((q["method"], u.netloc + chemin), set()).update(secrets)
for (methode, adresse), secrets in sorted(vus.items()):
    print(f"{methode:<6} {adresse}" + (f"  [secret masqué : {', '.join(secrets)}]" if secrets else ""))
print(f"{len(vus)} appel(s) distinct(s), {alertes} donnée(s) sensible(s). Ne partagez jamais le fichier HAR.")
