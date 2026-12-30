"""Vérifie qu'un assistant local répond depuis votre poste.
Usage : python verifier_local.py http://127.0.0.1:1234/v1"""
import ipaddress
import json
import socket
import sys
import urllib.parse
import urllib.request

base = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:1234/v1").rstrip("/")
hote = urllib.parse.urlparse(base).hostname
adresses = {a[4][0] for a in socket.getaddrinfo(hote, None)}
if not all(ipaddress.ip_address(a).is_loopback for a in adresses):
    sys.exit(f"REFUS : {hote} n'est pas votre poste. Aucune question n'a été envoyée.")
ouvre = urllib.request.build_opener(urllib.request.ProxyHandler({})).open
modeles = json.load(ouvre(f"{base}/models", timeout=10))["data"]
nom = modeles[0]["id"]
corps = {"model": nom, "messages": [{"role": "user", "content": "Réponds uniquement : prêt."}]}
r = ouvre(urllib.request.Request(f"{base}/chat/completions", json.dumps(corps).encode(), {"Content-Type": "application/json"}), timeout=120)
print(f"Adresse locale confirmée. Modèle : {nom}")
print("Réponse :", json.load(r)["choices"][0]["message"]["content"].strip())
