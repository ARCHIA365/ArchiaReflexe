"""Crée une copie sans métadonnées. L'original n'est pas modifié.
Usage : python nettoyer_photo.py photo.jpg copie.jpg"""
import pathlib
import sys
from PIL import Image, ImageOps

source, sortie = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
if sortie.exists():
    sys.exit("La copie existe déjà. Choisissez un autre nom.")
image = ImageOps.exif_transpose(Image.open(source)).convert("RGB")
propre = Image.new("RGB", image.size)
propre.paste(image)
propre.save(sortie, quality=92)
print(f"Copie créée : {sortie}. L'image visible n'a pas été modifiée.")
