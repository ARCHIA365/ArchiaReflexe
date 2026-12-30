"""Transforme un logo simple en SVG. Une seule couleur par zone, 2 à 8 couleurs.
Usage : python vectoriser.py logo.png logo.svg 3"""
import sys
import cv2
import numpy as np

source, sortie, nombre = sys.argv[1], sys.argv[2], int(sys.argv[3])
image = cv2.imread(source, cv2.IMREAD_COLOR)
if image is None:
    sys.exit("Image illisible.")
h, l = image.shape[:2]
zoom = max(1, round(1600 / max(h, l)))
grand = cv2.resize(image, None, fx=zoom, fy=zoom, interpolation=cv2.INTER_CUBIC)
grand = cv2.GaussianBlur(grand, (0, 0), zoom * 0.45)
# Les couleurs sont mesurées loin des bords, là où l'image n'est pas floue.
gris = image.astype(np.float32)
bords = np.abs(cv2.Laplacian(gris, cv2.CV_32F)).max(axis=2)
nets = cv2.erode((bords < 12).astype(np.uint8), np.ones((3, 3), np.uint8)) == 1
points = (gris[nets] if nets.sum() > 50 else gris.reshape(-1, 3)).astype(np.float32)
cv2.setRNGSeed(1)
_, _, couleurs = cv2.kmeans(points, nombre, None, (3, 40, 0.5), 8, cv2.KMEANS_PP_CENTERS)
ecarts = np.stack([np.linalg.norm(grand.astype(np.float32) - c, axis=2) for c in couleurs])
zones = ecarts.argmin(0)
ordre = sorted(range(nombre), key=lambda i: -(zones == i).sum())
hexa = lambda c: "#%02x%02x%02x" % tuple(int(round(v)) for v in c[::-1])
H, L = grand.shape[:2]
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {L} {H}">', f'<rect width="{L}" height="{H}" fill="{hexa(couleurs[ordre[0]])}"/>']
for i in ordre[1:]:
    masque = (zones == i).astype(np.uint8)
    masque = cv2.morphologyEx(masque, cv2.MORPH_OPEN, np.ones((zoom + 1, zoom + 1), np.uint8))
    contours, _ = cv2.findContours(masque, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    trace = ""
    for c in contours:
        if cv2.contourArea(c) < (zoom * 2) ** 2:
            continue
        c = cv2.approxPolyDP(c, zoom * 0.08, True).reshape(-1, 2)
        trace += "M" + "L".join(f"{x} {y}" for x, y in c) + "Z"
    if trace:
        svg.append(f'<path fill="{hexa(couleurs[i])}" fill-rule="evenodd" d="{trace}"/>')
svg.append("</svg>")
open(sortie, "w", encoding="utf-8").write("\n".join(svg))
print(f"{sortie} créé : {len(svg) - 3} zone(s) de couleur, image d'origine {l} x {h} pixels.")
