"""Sub-page /christmas-coloring-pages/ : one free sample page (PDF) + paid pack via Polar (BUY2). Also rewrites sitemap with both URLs."""
from shared import *
import os, shutil, glob
from PIL import Image
URL = BASE + "christmas-coloring-pages/"
BUY = E("BUY2", "#")
D = os.path.join(H, "docs", "christmas-coloring-pages"); CB = os.path.join(H, "..", "color", "build")
os.makedirs(os.path.join(D, "img"), exist_ok=True)
n = len(glob.glob(os.path.join(CB, "png", "*.png")))
shutil.copy(os.path.join(CB, "preview", "all.jpg"), os.path.join(D, "img", "all.jpg"))
shutil.copy(os.path.join(CB, "preview", "page.jpg"), os.path.join(D, "img", "page.jpg"))
# free sample: first page of the letter PDF as its own PDF
first = sorted(glob.glob(os.path.join(CB, "png", "*.png")))[0]
im = Image.open(first).convert("L"); W, Hh, m = 2550, 3300, 225
pg = Image.new("L", (W, Hh), 255); s = min((W - 2*m) / im.width, (Hh - 2*m - 90) / im.height)
t = im.resize((int(im.width*s), int(im.height*s))); pg.paste(t, ((W - t.width)//2, m + (Hh - 2*m - 90 - t.height)//2))
pg.convert("RGB").save(os.path.join(D, "free-christmas-coloring-page.pdf"), resolution=300)
aw, ah = Image.open(os.path.join(D, "img", "all.jpg")).size
TITLE = f"Cute Christmas Coloring Pages for Kids – {n} Printable Animal Pages (PDF) + 1 Free"
DESC = f"{n} cozy Christmas animal coloring pages with bold, simple lines for kids: Letter + A4 PDF. Download one page free, or the full pack for $3."
faq = [("Is there really a free page?", "Yes – the cocoa-mug critter page below is free to download and print, no email needed."),
       ("What's in the full pack?", f"{n} coloring pages as two PDFs (US Letter and A4, one drawing per page, 300 dpi) plus each page as a separate PNG."),
       ("What age is it for?", "Bold outlines and big shapes suit roughly ages 3–9, and grown-ups who like relaxing, simple designs."),
       ("Can teachers use it?", "Yes. You can print copies for your own class, library group or after-school club. Please don't share the files online."),
       ("Were they made with AI?", "Yes. The drawings were generated with the open Z-Image Turbo model and cleaned to pure black line art by scripts. They are original – no characters, brands or trademarks."),
       ("Refunds?", "Within 14 days – reply to your Polar receipt email.")]
keys, names = die_cuts()
frame = f'<div class="frame" style="--r:-2deg;max-width:380px"><img src="img/page.jpg" alt="Free Christmas coloring page: a cozy critter in a cocoa mug with snowflakes" width="850" height="1100"></div>'
peek = die("fox-lantern", names, "position:absolute;width:34%;right:-4%;bottom:-3%;z-index:2") + die("bunny-teacup", names, "position:absolute;width:26%;left:-2%;top:2%;z-index:2")
sections = f'<h3 style="margin-top:26px">Every page in the pack</h3><div class="frame" style="--r:.6deg;max-width:none;margin-top:18px"><img loading="lazy" src="img/all.jpg" alt="Thumbnails of all {n} Christmas coloring pages" width="{aw}" height="{ah}"></div>'
open(os.path.join(D, "index.html"), "w").write(product_page(path="christmas-coloring-pages/", title=TITLE, desc=DESC, og=URL + "img/all.jpg",
    h1=f"Cute Christmas coloring pages for kids: {n} cozy animal scenes",
    lede="A fox with hot chocolate, otters ice skating, mice decorating a gingerbread house, a penguin building a snowman and more. Thick, clean outlines that are easy for small hands, printed one picture per page.",
    media=frame, peek=peek, price="$3", buy=BUY, buy_label=f"Get all {n} pages", pills=[f"{n} pages", "Letter + A4 PDF", "Single-page PNGs"],
    free=("Free coloring page (PDF)", "free-christmas-coloring-page.pdf", "<p style='margin:.3em 0'>One full page to print now. No email, no sign-up.</p>"),
    has=[f"{n} coloring pages, one drawing per page", "US Letter PDF, 300 dpi", "A4 PDF, 300 dpi", "Each page as a separate PNG", "Classroom printing OK"],
    sections=sections, faq=faq, cross=cross_links("/christmas-coloring-pages/")))
print("coloring page ok", n)
