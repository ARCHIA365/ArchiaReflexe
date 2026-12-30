"""Affiche les métadonnées courantes d'une photo. Rien n'est envoyé sur Internet.
Usage : python lire_metadonnees.py photo.jpg"""
import sys
from PIL import Image, ExifTags

photo = Image.open(sys.argv[1])
exif = photo.getexif()
print(f"Fichier : {sys.argv[1]}")
trouve = 0
for code, valeur in exif.items():
    nom = ExifTags.TAGS.get(code, str(code))
    if nom not in ("GPSInfo", "ExifOffset"):
        trouve += 1
        print(f"  {nom} : {valeur}")
for nom, valeur in exif.get_ifd(0x8769).items():
    trouve += 1
    print(f"  {ExifTags.TAGS.get(nom, nom)} : {str(valeur)[:80]}")
gps = exif.get_ifd(0x8825)
if 2 in gps and 4 in gps:
    def degres(v, sens):
        d = float(v[0]) + float(v[1]) / 60 + float(v[2]) / 3600
        return -d if sens in ("S", "W") else d
    trouve += 1
    print(f"  POSITION : {degres(gps[2], gps.get(1)):.4f}, {degres(gps[4], gps.get(3)):.4f}")
for cle in ("xmp", "XML:com.adobe.xmp", "comment"):
    if cle in photo.info:
        trouve += 1
        print(f"  {cle} : présent")
print(f"{trouve} information(s) trouvée(s).")
