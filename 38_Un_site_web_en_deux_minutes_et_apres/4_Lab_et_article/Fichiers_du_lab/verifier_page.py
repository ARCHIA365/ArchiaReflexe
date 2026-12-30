"""Contrôle rapide d'une page web enregistrée sur votre poste.
Usage : python verifier_page.py page.html"""
import re
import sys
from html.parser import HTMLParser

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.b, self.etiquettes = [], set()
    def handle_starttag(self, nom, attributs):
        a = dict(attributs)
        self.b.append((nom, a))
        if nom == "label" and a.get("for"):
            self.etiquettes.add(a["for"])

html = open(sys.argv[1], encoding="utf-8").read()
p = Page()
p.feed(html)
a = []
de = lambda n: [x for t, x in p.b if t == n]
if not any(x.get("lang") for x in de("html")): a.append("langue de la page absente")
if not re.search(r"<title>\s*\S", html): a.append("titre de la page absent")
if not any(x.get("name") == "viewport" for x in de("meta")): a.append("affichage sur téléphone non prévu")
if len(de("h1")) != 1: a.append(f"{len(de('h1'))} titre(s) principal(aux) au lieu d'un")
a += [f"image sans texte de remplacement : {x.get('src')}" for x in de("img") if "alt" not in x]
a += [f"champ sans étiquette : {x.get('name') or x.get('id')}" for x in de("input") if x.get("type") not in ("hidden", "submit") and x.get("id") not in p.etiquettes and not x.get("aria-label")]
if "mentions" not in html.lower(): a.append("lien vers les mentions légales introuvable")
if de("form") and "confidentialité" not in html.lower(): a.append("formulaire sans information sur les données")
externes = sorted({m for m in re.findall(r"""src=["']https?://([^/"']+)""", html)})
if externes: a.append("contenus chargés depuis : " + ", ".join(externes))
for x in a: print("À vérifier :", x)
print(f"{len(a)} point(s) à vérifier.")
