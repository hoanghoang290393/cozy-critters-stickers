"""Free bingo card generator page (/bingo-card-generator/) – engineering-as-marketing for the paid picture bingo + bundle."""
import os
from PIL import Image, ImageDraw, ImageFont
import shared
H = os.path.dirname(os.path.abspath(__file__));
def tool_html(name, dest):
    s = open(os.path.join(H, "tool", name)).read()
    s = s.replace("/*SHARED*/", shared.CSS).replace("<!--HEADER-->", shared.header("/#tools")).replace("<!--FOOTER-->", shared.footer())
    open(dest, "w").write(s)
D = os.path.join(H, "docs", "bingo-card-generator"); os.makedirs(D, exist_ok=True)
tool_html("bingo.html", os.path.join(D, "index.html"))
c = Image.new("RGB", (1200, 630), (230, 205, 166)); d = ImageDraw.Draw(c)
F = lambda s: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf", s)
d.text((600, 120), "Free Bingo Card Generator", font=F(68), fill=(126, 21, 32), anchor="mm")
d.text((600, 200), "paste words · 3x3 to 5x5 · up to 100 unique cards · print", font=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 32), fill=(29, 92, 62), anchor="mm")
words = ["Santa", "Elf", "Star", "Bell", "Snow", "Gift", "Tree", "FREE", "Sled", "Cocoa", "Holly", "Wreath"]
x0, y0, s = 330, 260, 135
for i in range(3):
    for j in range(4):
        w = words[i * 4 + j]; x, y = x0 + j * s, y0 + i * s * 0.9
        d.rectangle([x, y, x + s, y + s * 0.9], outline=(43, 35, 32), width=4, fill=(243, 234, 216) if w == "FREE" else (255, 255, 255))
        d.text((x + s / 2, y + s * 0.45), w, font=F(30), fill=(43, 35, 32), anchor="mm")
c.save(os.path.join(D, "og.jpg"), quality=88); print("tool ok")

D2 = os.path.join(H, "docs", "secret-santa-generator"); os.makedirs(D2, exist_ok=True)
tool_html("santa.html", os.path.join(D2, "index.html"))
c = Image.new("RGB", (1200, 630), (230, 205, 166)); d = ImageDraw.Draw(c)
d.text((600, 150), "Free Secret Santa Generator", font=F(70), fill=(126, 21, 32), anchor="mm")
d.text((600, 240), "no sign-up · no emails · one private link per person", font=ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 34), fill=(29, 92, 62), anchor="mm")
for i, (n, col) in enumerate([("Anna", (162, 59, 42)), ("Ben", (47, 93, 70)), ("Chloe", (90, 60, 110)), ("David", (180, 120, 40))]):
    x = 165 + i * 230; d.rounded_rectangle([x, 330, x + 190, 520], 24, fill=col)
    d.rectangle([x + 85, 330, x + 105, 520], fill=(255, 255, 255)); d.rectangle([x, 410, x + 190, 430], fill=(255, 255, 255))
    d.text((x + 95, 560), n, font=F(34), fill=(43, 35, 32), anchor="mm")
c.save(os.path.join(D2, "og.jpg"), quality=88); print("santa ok")

D3 = os.path.join(H, "docs", "white-elephant-generator"); os.makedirs(D3, exist_ok=True)
tool_html("elephant.html", os.path.join(D3, "index.html"))
T = lambda s: ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf", s)
c = Image.new("RGB", (1200, 630), (230, 205, 166)); d = ImageDraw.Draw(c)
d.text((600, 130), "Free White Elephant Generator", font=T(68), fill=(126, 21, 32), anchor="mm")
d.text((600, 215), "random order · steal tracker · printable numbers", font=T(36), fill=(29, 92, 62), anchor="mm")
for i, (lab, own, st) in enumerate([("Candle set", "Anna", "stolen 2x"), ("Mini drone", "Ben", "frozen"), ("Cozy socks", "Chloe", "stolen 0x")]):
    x = 120 + i * 330; d.rounded_rectangle([x, 290, x + 300, 520], 10, fill=(255, 255, 255), outline=(197, 139, 28), width=5)
    d.text((x + 150, 345), lab, font=T(38), fill=(31, 42, 51), anchor="mm")
    d.text((x + 150, 405), "with " + own, font=T(30), fill=(91, 107, 118), anchor="mm")
    d.text((x + 150, 465), st, font=T(30), fill=(181, 71, 58), anchor="mm")
c.save(os.path.join(D3, "og.jpg"), quality=88); print("elephant ok")
