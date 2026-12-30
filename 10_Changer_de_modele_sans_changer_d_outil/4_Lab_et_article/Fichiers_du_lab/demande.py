"""Envoie une demande à la passerelle locale et mesure la durée."""
import json
import time
import urllib.request

corps = {
    "model": "claude-sonnet-4-5",
    "max_tokens": 200,
    "messages": [{"role": "user", "content": "Bonjour, ceci est un test ARCHIALEARN."}],
}
requete = urllib.request.Request(
    "http://127.0.0.1:8082/v1/messages",
    data=json.dumps(corps).encode("utf-8"),
    headers={"Content-Type": "application/json"},
)
debut = time.perf_counter()
with urllib.request.urlopen(requete, timeout=120) as reponse:
    resultat = json.load(reponse)
print(resultat["content"][0]["text"])
print(f"Durée : {time.perf_counter() - debut:.1f} s")
