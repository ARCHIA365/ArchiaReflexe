"""Crée une photo fictive avec des métadonnées de démonstration."""
from PIL import Image, ImageDraw

photo = Image.new("RGB", (1200, 800), "#9cc7e8")
dessin = ImageDraw.Draw(photo)
dessin.rectangle((0, 560, 1200, 800), fill="#6f8f5f")
dessin.rectangle((700, 250, 1050, 600), fill="#d9c7a3")
dessin.rectangle((760, 330, 990, 390), fill="#ffffff")
dessin.text((790, 345), "SALLE ARCHIALEARN", fill="#14263a", font_size=20)

exif = Image.Exif()
exif[0x010F] = "Marque fictive"
exif[0x0110] = "Telephone de demonstration"
exif[0x0132] = "2026:12:29 18:30:00"
gps = exif.get_ifd(0x8825)
gps[1], gps[2] = "N", (48.0, 51.0, 30.0)
gps[3], gps[4] = "E", (2.0, 17.0, 40.0)
photo.save("photo_test.jpg", exif=exif, quality=92)
print("photo_test.jpg créée avec une position de démonstration.")
