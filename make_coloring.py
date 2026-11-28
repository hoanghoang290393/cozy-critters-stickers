"""Sub-page /christmas-coloring-pages/ : one free sample page (PDF) + paid pack via Polar (BUY2). Also rewrites sitemap with both URLs."""
import html, json, os, shutil, glob
from PIL import Image
BASE = "https://hoanghoang290393.github.io/cozy-critters-stickers/"
URL = BASE + "christmas-coloring-pages/"
BUY = os.environ.get("BUY2", "#"); STICK = BASE
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "docs", "christmas-coloring-pages"); CB = os.path.join(H, "..", "color", "build")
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
ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}) + "</script>"
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(TITLE)}</title><meta name="description" content="{html.escape(DESC)}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{html.escape(TITLE)}"><meta property="og:description" content="{html.escape(DESC)}"><meta property="og:image" content="{URL}img/all.jpg"><meta name="twitter:card" content="summary_large_image">
{ld}<style>
body{{margin:0;background:#EEF4EF;color:#26332B;font:17px/1.6 "Avenir Next","Trebuchet MS",sans-serif}}.w{{max-width:900px;margin:0 auto;padding:0 18px}}
h1{{font-family:Georgia,serif;font-size:2.2rem;line-height:1.15;color:#2F5D46;margin:.8em 0 .3em}}h2{{font-family:Georgia,serif;color:#7A2E1F;margin-top:2em}}
.btn{{display:inline-block;background:#7A2E1F;color:#fff;text-decoration:none;font-weight:700;padding:14px 28px;border-radius:12px;box-shadow:0 4px 0 #50190F;margin:4px 6px 4px 0}}
.ghost{{background:#fff;color:#2F5D46;box-shadow:0 4px 0 #b9cdbf}}img{{max-width:100%;height:auto;border-radius:12px;display:block}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:center}}@media(max-width:700px){{.two{{grid-template-columns:1fr}}}}
details{{border-bottom:1px dashed #b9cdbf;padding:.5em 0}}summary{{font-weight:700;cursor:pointer}}footer{{margin:3em 0 2em;font-size:.85rem;color:#5d6e63}}a{{color:#2F5D46}}
</style></head><body><main class="w">
<h1>Cute Christmas coloring pages for kids – {n} cozy animal scenes</h1>
<p>A fox with hot chocolate, otters ice skating, mice decorating a gingerbread house, a penguin building a snowman and more. Thick, clean outlines that are easy for small hands, printed one picture per page.</p>
<div class="two"><img src="img/page.jpg" alt="Free Christmas coloring page: a cozy critter in a cocoa mug with snowflakes" width="850" height="1100">
<div><h2 style="margin-top:0">Free page</h2><p>Print this one now – no email, no sign-up.</p>
<p><a class="btn ghost" href="free-christmas-coloring-page.pdf" download>Free coloring page (PDF)</a></p>
<h2>Full pack</h2><p>{n} pages · US Letter + A4 PDF · single-page PNGs · classroom use OK.</p>
<p><a class="btn" href="{BUY}">Get all {n} pages – $3</a></p></div></div>
<h2>Every page in the pack</h2><img loading="lazy" src="img/all.jpg" alt="Thumbnails of all {n} Christmas coloring pages" width="{aw}" height="{ah}">
<h2>Questions</h2>{''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)}
<p style="margin-top:1.5em"><a class="btn" href="{BUY}">Get all {n} pages – $3</a> <a class="btn ghost" href="{STICK}">Matching sticker pack →</a></p>
<footer>Cozy Critters by MacAppKit · Payments by Polar (merchant of record) · No cookies, no tracking.</footer></main>
<script>if(new URLSearchParams(location.search).get("thanks")){{var b=document.createElement("div");b.style.cssText="position:sticky;top:0;background:#2F5D46;color:#fff;padding:14px;text-align:center;font-weight:700";b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too).";document.body.prepend(b)}}</script>
</body></html>"""
open(os.path.join(D, "index.html"), "w").write(page)
open(os.path.join(H, "docs", "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc></url><url><loc>{URL}</loc></url></urlset>\n')
print("coloring page ok", n)
