"""Free bingo card generator page (/bingo-card-generator/) – engineering-as-marketing for the paid picture bingo + bundle."""
import os, shutil
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "docs", "bingo-card-generator"); os.makedirs(D, exist_ok=True)
shutil.copy(os.path.join(H, "tool", "bingo.html"), os.path.join(D, "index.html"))
c = Image.new("RGB", (1200, 630), (251, 246, 238)); d = ImageDraw.Draw(c)
F = lambda s: ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia Bold.ttf", s)
d.text((600, 120), "Free Bingo Card Generator", font=F(68), fill=(155, 44, 44), anchor="mm")
d.text((600, 200), "paste words · 3x3 to 5x5 · up to 100 unique cards · print", font=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 32), fill=(47, 93, 70), anchor="mm")
words = ["Santa", "Elf", "Star", "Bell", "Snow", "Gift", "Tree", "FREE", "Sled", "Cocoa", "Holly", "Wreath"]
x0, y0, s = 330, 260, 135
for i in range(3):
    for j in range(4):
        w = words[i * 4 + j]; x, y = x0 + j * s, y0 + i * s * 0.9
        d.rectangle([x, y, x + s, y + s * 0.9], outline=(43, 35, 32), width=4, fill=(243, 234, 216) if w == "FREE" else (255, 255, 255))
        d.text((x + s / 2, y + s * 0.45), w, font=F(30), fill=(43, 35, 32), anchor="mm")
c.save(os.path.join(D, "og.jpg"), quality=88); print("tool ok")
