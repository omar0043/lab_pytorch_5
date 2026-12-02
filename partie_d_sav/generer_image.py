from PIL import Image, ImageDraw
from pathlib import Path

dossier = Path(__file__).parent / "images"
dossier.mkdir(exist_ok=True)

image = Image.new("RGB", (600, 350), "white")
draw = ImageDraw.Draw(image)

draw.rounded_rectangle(
    (50, 50, 550, 300),
    radius=20,
    fill="#333333"
)

draw.text((230, 80), "PX-200", fill="white")

# Voyant orange
draw.ellipse((100, 140, 160, 200), fill="orange")

# Pictogramme papier
draw.rectangle((250, 130, 350, 240), outline="white", width=5)
draw.line((270, 160, 330, 160), fill="white", width=3)
draw.line((270, 180, 330, 180), fill="white", width=3)

image.save(dossier / "img_px200_01.png")

print("Image de test créée avec succès.")