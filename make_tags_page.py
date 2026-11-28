"""Sub-page /christmas-gift-tags/ : 3 free tags (PDF) + paid pack (BUY3). Rewrites sitemap with all pages."""
import html, json, os, shutil
from PIL import Image
BASE = "https://hoanghoang290393.github.io/cozy-critters-stickers/"
URL = BASE + "christmas-gift-tags/"
BUY = os.environ.get("BUY3", "#")
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "docs", "christmas-gift-tags"); TB = os.path.join(H, "..", "tags", "build")
os.makedirs(os.path.join(D, "img"), exist_ok=True)
for f in ("all.jpg", "sheet.jpg"):
    shutil.copy(os.path.join(TB, "preview", f), os.path.join(D, "img", f))
shutil.copy(os.path.join(TB, "free-christmas-gift-tags.pdf"), os.path.join(D, "free-christmas-gift-tags.pdf"))
aw, ah = Image.open(os.path.join(D, "img", "all.jpg")).size
TITLE = "Cute Printable Christmas Gift Tags – 30 Animal Tags (PDF) + 3 Free"
DESC = "30 printable Christmas gift tags with cozy animal art – To/From and Merry Christmas styles, Letter + A4 PDF. Print 3 free, or get all 30 for $3."
faq = [("Are the free tags really free?", "Yes – download the 3-tag sample PDF below and print it. No email or sign-up."),
       ("What's in the full pack?", "30 tags: 15 animal designs in two styles (To/From lines, and Merry Christmas). Two PDFs, US Letter and A4, 9 tags per page at 300 dpi."),
       ("How big are the tags?", "2.5 × 3.5 inches (about 6.4 × 8.9 cm), with a punch-hole circle at the top."),
       ("What paper should I use?", "Card stock or heavy matte paper (65–110 lb / 175–300 gsm). Print at 100% scale, cut along the outer border, punch the hole and add ribbon."),
       ("Can I use them on things I sell?", "Yes, you can attach up to 500 printed tags a year to gifts or products you sell. Reselling or sharing the files is not allowed."),
       ("Were they made with AI?", "Yes. The art was generated with the open Z-Image Turbo model, then cleaned and laid out by scripts. Original designs – no characters, brands or trademarks."),
       ("Refunds?", "Within 14 days – reply to your Polar receipt email.")]
ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}) + "</script>"
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(TITLE)}</title><meta name="description" content="{html.escape(DESC)}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{html.escape(TITLE)}"><meta property="og:description" content="{html.escape(DESC)}"><meta property="og:image" content="{URL}img/all.jpg"><meta name="twitter:card" content="summary_large_image">
{ld}<style>
body{{margin:0;background:#FDF7E4;color:#3B2A22;font:17px/1.6 "Avenir Next","Trebuchet MS",sans-serif}}.w{{max-width:900px;margin:0 auto;padding:0 18px}}
h1{{font-family:Georgia,serif;font-size:2.2rem;line-height:1.15;color:#7A2E1F;margin:.8em 0 .3em}}h2{{font-family:Georgia,serif;color:#5A3C6E;margin-top:2em}}
.btn{{display:inline-block;background:#5A3C6E;color:#fff;text-decoration:none;font-weight:700;padding:14px 28px;border-radius:12px;box-shadow:0 4px 0 #3A2548;margin:4px 6px 4px 0}}
.ghost{{background:#fff;color:#5A3C6E;box-shadow:0 4px 0 #d8c9e3}}img{{max-width:100%;height:auto;border-radius:12px;display:block}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:center}}@media(max-width:700px){{.two{{grid-template-columns:1fr}}}}
details{{border-bottom:1px dashed #e0cfa8;padding:.5em 0}}summary{{font-weight:700;cursor:pointer}}footer{{margin:3em 0 2em;font-size:.85rem;color:#7d6a5c}}a{{color:#5A3C6E}}
</style></head><body><main class="w">
<h1>Cute printable Christmas gift tags – 30 cozy animal tags</h1>
<p>A capybara with cocoa, a cat tangled in the lights, a sloth in a wreath, a duck in a snow globe and more – each with "To / From" lines or a "Merry Christmas" greeting. Print, cut, punch, tie.</p>
<div class="two"><img src="img/sheet.jpg" alt="Printable sheet of 9 Christmas animal gift tags with To and From lines" width="850" height="1100">
<div><h2 style="margin-top:0">3 free tags</h2><p>Print a sample sheet now – no email, no sign-up.</p>
<p><a class="btn ghost" href="free-christmas-gift-tags.pdf" download>Free gift tags (PDF)</a></p>
<h2>Full pack</h2><p>30 tags · 2.5 × 3.5 in · US Letter + A4 PDF · OK for small shops.</p>
<p><a class="btn" href="{BUY}">Get all 30 tags – $3</a></p></div></div>
<h2>Both tag styles</h2><img loading="lazy" src="img/all.jpg" alt="Christmas gift tags in To/From and Merry Christmas styles" width="{aw}" height="{ah}">
<h2>Questions</h2>{''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)}
<p style="margin-top:1.5em"><a class="btn" href="{BUY}">Get all 30 tags – $3</a> <a class="btn ghost" href="{BASE}">Matching stickers →</a> <a class="btn ghost" href="{BASE}christmas-coloring-pages/">Coloring pages →</a></p>
<footer>Cozy Critters by MacAppKit · Payments by Polar (merchant of record) · No cookies, no tracking.</footer></main>
<script>if(new URLSearchParams(location.search).get("thanks")){{var b=document.createElement("div");b.style.cssText="position:sticky;top:0;background:#5A3C6E;color:#fff;padding:14px;text-align:center;font-weight:700";b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too).";document.body.prepend(b)}}</script>
</body></html>"""
open(os.path.join(D, "index.html"), "w").write(page)
urls = [BASE] + [BASE + d + "/" for d in ("christmas-coloring-pages", "christmas-gift-tags") if os.path.exists(os.path.join(H, "docs", d, "index.html"))]
open(os.path.join(H, "docs", "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
print("tags page ok")
