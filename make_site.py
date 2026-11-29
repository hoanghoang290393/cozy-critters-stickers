"""Sales page for the Cozy Critters Christmas Sticker Pack. BUY is filled in after the Polar checkout link exists."""
from bundle import BUNDLE
import html, json, os, shutil
BASE = "https://hoanghoang290393.github.io/cozy-critters-stickers/"
BUY = os.environ.get("BUY", "#")
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "docs"); P = os.path.join(H, "..")
meta = json.load(open(os.path.join(P, "meta.json")))
n = len([k for k in meta if os.path.exists(os.path.join(P, "build", "png", k + ".png"))])
os.makedirs(os.path.join(D, "img"), exist_ok=True)
for f in ("all.jpg", "hero.jpg", "sheet.jpg"):
    shutil.copy(os.path.join(P, "build", "preview", f), os.path.join(D, "img", f))
TITLE = f"Cozy Critters Christmas Sticker Pack – {n} Printable & Digital Stickers (PNG + PDF)"
DESC = f"{n} cute Christmas animal stickers: transparent PNGs for GoodNotes and digital planners, plus print-and-cut sheets (Letter + A4). $4 instant download."
faq = [("What do I get?", f"{n} transparent PNG stickers (2000×2000 px) and two printable PDF sheets (US Letter and A4, 300 dpi), in one ZIP."),
       ("Can I use them in GoodNotes or Notability?", "Yes. Import the PNGs as images or add them to your sticker collection; the background is transparent."),
       ("Can I print them?", "Yes. Print the PDF on sticker paper at 100% scale and cut around each sticker, by hand or with a cutting machine."),
       ("Were they made with AI?", "Yes. The designs were generated with the open Z-Image Turbo model and cleaned up by scripts. They are original – no characters, brands or trademarks."),
       ("Can I sell things with them?", "You can use them on up to 200 handmade items you sell (cards, gift tags) as part of a larger product. Reselling the files or uploading them to print-on-demand sites is not allowed."),
       ("Refunds?", "Within 14 days – reply to your Polar receipt email.")]
ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}) + "</script>"
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(TITLE)}</title><meta name="description" content="{html.escape(DESC)}"><link rel="canonical" href="{BASE}">
<meta property="og:title" content="{html.escape(TITLE)}"><meta property="og:description" content="{html.escape(DESC)}"><meta property="og:image" content="{BASE}img/hero.jpg"><meta name="twitter:card" content="summary_large_image">
{ld}<style>
body{{margin:0;background:#FBF4EA;color:#3B2A22;font:17px/1.6 "Avenir Next","Trebuchet MS",sans-serif}}.w{{max-width:900px;margin:0 auto;padding:0 18px}}
h1{{font-family:Georgia,serif;font-size:2.3rem;line-height:1.15;color:#7A2E1F;margin:.8em 0 .3em}}h2{{font-family:Georgia,serif;color:#2F5D46;margin-top:2em}}
.btn{{display:inline-block;background:#2F5D46;color:#fff;text-decoration:none;font-weight:700;padding:14px 28px;border-radius:12px;box-shadow:0 4px 0 #1E3D2E}}
img{{max-width:100%;height:auto;border-radius:14px;display:block}}.pill{{display:inline-block;background:#F1DCC4;border-radius:99px;padding:3px 12px;font-size:.85rem;margin:2px}}
details{{border-bottom:1px dashed #D9BFA3;padding:.5em 0}}summary{{font-weight:700;cursor:pointer}}footer{{margin:3em 0 2em;font-size:.85rem;color:#7d6a5c}}a{{color:#2F5D46}}
</style></head><body><main class="w">
<h1>{n} cozy Christmas critters, ready to print or drop into your planner</h1>
<p>An axolotl with hot cocoa, a duck in a snow globe, a cat tangled in the lights, a corgi in antlers and more. Transparent PNGs for digital planners plus print-and-cut sheets for sticker paper.</p>
<p><span class="pill">{n} PNG stickers · 2000 px</span><span class="pill">Letter + A4 PDF sheets</span><span class="pill">GoodNotes · Notability · Cricut</span></p>
<p><a class="btn" href="{BUY}">Download the pack – $4</a></p>
<img src="img/hero.jpg" alt="Six of the Christmas animal stickers" width="1350" height="930">
<h2>Every sticker in the pack</h2><img loading="lazy" src="img/all.jpg" alt="All stickers in the pack">
<h2>Printable sheet</h2><img loading="lazy" src="img/sheet.jpg" alt="Printable sticker sheet, US Letter" style="max-width:420px">
<h2>More cozy critters</h2><p>Same characters as <a href="christmas-coloring-pages/">printable coloring pages for kids</a> (one page free), <a href="christmas-gift-tags/">printable gift tags</a> (3 tags free) and <a href="christmas-bingo-printable/">Christmas picture bingo</a> (2 cards free). Free tools: <a href="bingo-card-generator/">bingo card generator</a>, <a href="secret-santa-generator/">Secret Santa generator</a>, <a href="white-elephant-generator/">White Elephant generator</a>. Free games for kids and family night: <a href="https://hoanghoang290393.github.io/pocketfair/">Pocketfair</a>. All free samples in one place: <a href="free-christmas-printables-for-kids/">free Christmas printables for kids</a>.</p>
<h2>Questions</h2>{''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)}
{BUNDLE}
<p style="margin-top:1.5em"><a class="btn" href="{BUY}">Download the pack – $4</a></p>
<footer>Cozy Critters by MacAppKit · Payments by Polar (merchant of record) · No cookies, no tracking.</footer></main>
<script>if(new URLSearchParams(location.search).get("thanks")){{var b=document.createElement("div");b.style.cssText="position:sticky;top:0;background:#2F5D46;color:#fff;padding:14px;text-align:center;font-weight:700";b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too).";document.body.prepend(b)}}</script>
</body></html>"""
open(os.path.join(D, "index.html"), "w").write(page)
open(os.path.join(D, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(D, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc></url></urlset>\n')
print("site ok", n)
