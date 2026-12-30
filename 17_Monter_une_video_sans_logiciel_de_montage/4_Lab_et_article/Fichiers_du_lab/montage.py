"""Crée une vidéo verticale de 20 secondes à partir du fichier scenes.csv.
Prérequis : FFmpeg et Pillow. Usage : python montage.py"""
import csv
import pathlib
import subprocess
import tempfile
from PIL import Image, ImageDraw, ImageFont

L, H = 1080, 1920
scenes = list(csv.DictReader(open("scenes.csv", encoding="utf-8-sig"), delimiter=";"))
total = sum(float(s["duree"]) for s in scenes)

def police(taille):
    # Polices courantes sous Windows, macOS et Linux.
    for nom in ("arial.ttf", "Arial.ttf", "DejaVuSans.ttf", "LiberationSans-Regular.ttf"):
        try:
            return ImageFont.truetype(nom, taille)
        except OSError:
            pass
    raise SystemExit("Police introuvable. Placez un fichier arial.ttf dans ce dossier.")

def couper(dessin, texte, fonte, largeur):
    lignes, ligne = [], ""
    for mot in texte.split():
        essai = f"{ligne} {mot}".strip()
        if dessin.textlength(essai, font=fonte) > largeur and ligne:
            lignes.append(ligne)
            ligne = mot
        else:
            ligne = essai
    return "\n".join(lignes + [ligne])

with tempfile.TemporaryDirectory() as dossier:
    dossier = pathlib.Path(dossier)
    commande = ["ffmpeg", "-y", "-v", "error"]
    filtres = []
    for i, scene in enumerate(scenes):
        image = Image.new("RGB", (L, H), scene["fond"])
        dessin = ImageDraw.Draw(image)
        dessin.multiline_text((90, 560), couper(dessin, scene["titre"], police(104), 900), font=police(104), fill="white", spacing=22)
        dessin.multiline_text((90, 1100), couper(dessin, scene["texte"], police(58), 900), font=police(58), fill="#d5e6f5", spacing=16)
        image.save(dossier / f"{i}.png")
        duree = float(scene["duree"])
        commande += ["-loop", "1", "-t", str(duree), "-framerate", "30", "-i", str(dossier / f"{i}.png")]
        filtres.append(f"[{i}:v]fade=in:st=0:d=0.4,fade=out:st={duree - 0.4}:d=0.4,format=yuv420p[v{i}]")
    n = len(scenes)
    # Son de test produit par FFmpeg : aucun fichier extérieur, aucune licence à vérifier.
    commande += ["-f", "lavfi", "-t", str(total), "-i", "sine=frequency=220:sample_rate=44100"]
    filtres.append("".join(f"[v{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]")
    filtres.append(f"[{n}:a]volume=0.08,afade=in:d=1,afade=out:st={total - 1}:d=1[a]")
    subprocess.run(commande + ["-filter_complex", ";".join(filtres), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-c:a", "aac", "video.mp4"], check=True)
print(f"video.mp4 créée : {n} scènes, {total:.0f} secondes.")
