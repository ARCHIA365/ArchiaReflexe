"""Crée une présentation animée dans un seul fichier HTML.
Usage : python creer_presentation.py diapos.csv presentation.html"""
import csv
import html
import sys

d = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig"), delimiter=";"))
for i, x in enumerate(d, 1):
    n = len(f"{x['titre']} {x['texte']}".split())
    print(f"Diapositive {i} : {n} mots" + ("  [trop de texte]" if n > 20 else ""))
sections = "\n".join(f'<section{" class=active" if i == 0 else ""}><h1>{html.escape(x["titre"])}</h1><p>{html.escape(x["texte"])}</p></section>' for i, x in enumerate(d))
open(sys.argv[2], "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{html.escape(d[0]['titre'])}</title>
<style>body{{margin:0;background:#050d1f;color:#fff;font-family:Arial,sans-serif}}section{{position:fixed;inset:0;display:flex;flex-direction:column;justify-content:center;padding:8vw;opacity:0;visibility:hidden;transform:translateY(30px);transition:opacity .6s,transform .6s}}section.active{{opacity:1;visibility:visible;transform:none}}h1{{font-size:7vw;margin:0 0 3vw}}p{{font-size:3vw;color:#a9cdf0;margin:0}}@media (prefers-reduced-motion:reduce){{section{{transition:none;transform:none}}}}</style></head>
<body>{sections}
<script>const s=[...document.querySelectorAll('section')];let i=0;const aller=n=>{{s[i].classList.remove('active');i=Math.max(0,Math.min(s.length-1,i+n));s[i].classList.add('active')}};
addEventListener('keydown',e=>{{if(['ArrowRight',' '].includes(e.key))aller(1);if(e.key==='ArrowLeft')aller(-1)}});addEventListener('click',()=>aller(1));</script></body></html>""")
print(f"{sys.argv[2]} créé. Flèches ou clic pour avancer.")
