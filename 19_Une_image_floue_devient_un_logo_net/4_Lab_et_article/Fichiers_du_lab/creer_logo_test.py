"""Crée un logo fictif, petit et flou."""
from PIL import Image, ImageDraw, ImageFont

grand = Image.new("RGB", (960, 480), "white")
d = ImageDraw.Draw(grand)
d.ellipse((60, 90, 360, 390), fill="#14263a")
d.polygon([(130, 320), (210, 150), (290, 320)], fill="#f0a83a")
d.text((420, 150), "NOVA", font=ImageFont.load_default(170), fill="#14263a")
grand.resize((160, 80), Image.LANCZOS).save("logo_flou.png")
print("logo_flou.png créé : 160 x 80 pixels.")
