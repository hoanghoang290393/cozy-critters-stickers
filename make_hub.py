"""Hub page /free-christmas-printables-for-kids/ : lists every free sample (no sign-up) + paid sets + bundle."""
from bundle import BUNDLE
import html, json, os
BASE = "https://hoanghoang290393.github.io/cozy-critters-stickers/"
URL = BASE + "free-christmas-printables-for-kids/"
E = os.environ.get
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "docs", "free-christmas-printables-for-kids"); os.makedirs(D, exist_ok=True)
TITLE = "Free Christmas Printables for Kids – Coloring Page, Bingo Cards, Gift Tags (PDF)"
DESC = "Free cute Christmas printables for kids, no sign-up: a coloring page, 2 picture bingo cards and 3 gift tags. Print at home on Letter or A4."
items = [
    ("Free Christmas coloring page", "One full-page critter coloring sheet with thick, simple lines – good for ages 3–8.",
     BASE + "christmas-coloring-pages/free-christmas-coloring-page.pdf", BASE + "christmas-coloring-pages/img/page.jpg",
     BASE + "christmas-coloring-pages/", "All 16 coloring pages – $3", E("BUY2", "#")),
    ("2 free Christmas picture bingo cards", "Picture-only bingo, so kids who can't read yet can play. Try 2 cards before a class party.",
     BASE + "christmas-bingo-printable/free-christmas-bingo-cards.pdf", BASE + "christmas-bingo-printable/img/bingo.jpg",
     BASE + "christmas-bingo-printable/", "30 cards + calling cards + memory game – $4", E("BUY4", "#")),
    ("3 free Christmas gift tags", "To/From tags with cozy animals. Print on card stock, cut, punch and tie on.",
     BASE + "christmas-gift-tags/free-christmas-gift-tags.pdf", BASE + "christmas-gift-tags/img/sheet.jpg",
     BASE + "christmas-gift-tags/", "All 30 gift tags – $3", E("BUY3", "#")),
]
cards = "".join(f'''<div class="card"><img loading="lazy" src="{img}" alt="{html.escape(t)}"><div><h2>{html.escape(t)}</h2><p>{html.escape(d)}</p>
<p><a class="btn" href="{pdf}" download>Download free PDF</a></p><p class="more">Want more? <a href="{page}">{html.escape(label)}</a> · <a href="{buy}">buy now</a></p></div></div>''' for t, d, pdf, img, page, label, buy in items)
faq = [("Are these really free?", "Yes. Click the button and the PDF downloads – no email, no account, no watermark."),
       ("What paper size?", "The free PDFs print on US Letter and A4 (print at 100% / actual size)."),
       ("Can teachers use them in class?", "Yes, print as many copies as you need for your own classroom or family."),
       ("Who made them?", "The critter artwork was generated with an open AI image model (Z-Image Turbo) and laid out into printables with scripts. Original designs, no licensed characters.")]
ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}) + "</script>"
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(TITLE)}</title><meta name="description" content="{html.escape(DESC)}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{html.escape(TITLE)}"><meta property="og:description" content="{html.escape(DESC)}"><meta property="og:image" content="{BASE}img/bundle.jpg"><meta name="twitter:card" content="summary_large_image">
{ld}<style>
body{{margin:0;background:#FBF4E8;color:#33261F;font:17px/1.6 "Avenir Next","Trebuchet MS",sans-serif}}.w{{max-width:940px;margin:0 auto;padding:0 18px}}
h1{{font-family:Georgia,serif;font-size:2.3rem;line-height:1.15;color:#8E2B22;margin:.8em 0 .3em}}h2{{font-family:Georgia,serif;color:#2F5D46;margin:.2em 0}}
.card{{display:flex;gap:22px;align-items:center;background:#fff;border-radius:16px;padding:16px;margin:18px 0;box-shadow:0 3px 12px #0001}}
.card img{{width:230px;max-width:40%;border-radius:10px;border:1px solid #eee}}@media(max-width:620px){{.card{{flex-direction:column}}.card img{{max-width:100%;width:100%}}}}
.btn{{display:inline-block;background:#2F5D46;color:#fff;text-decoration:none;font-weight:700;padding:12px 24px;border-radius:12px;box-shadow:0 4px 0 #1E3D2E}}
.more{{font-size:.95rem}}a{{color:#8E2B22}}details{{background:#fff;border-radius:10px;padding:10px 14px;margin:8px 0}}summary{{font-weight:700;cursor:pointer}}
footer{{margin:3em 0 2em;font-size:.85rem;color:#7a6a5f}}</style></head><body><main class="w">
<h1>Free Christmas printables for kids</h1>
<p>Three cozy-critter printables you can download right now – no sign-up, no email. Print at home for a class party, a rainy December afternoon or the kids' table at Christmas dinner.</p>
{cards}
{BUNDLE}
<h2>Questions</h2>{''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)}
<p><b>Free tools:</b> <a href="{BASE}bingo-card-generator/">bingo card generator</a> (paste any words, up to 100 unique cards) · <a href="{BASE}secret-santa-generator/">Secret Santa generator</a> (private links, no sign-up) · <a href="{BASE}white-elephant-generator/">White Elephant generator</a> (turn order + steal tracker). Party games on paper: the <a href="https://buy.polar.sh/polar_cl_4e4fhGzYPdjMZvdtDWkCdpmnU1Dq3MJ2HsXyF1eNumG">Party Night Card Pack</a> (240 printable trivia cards + 320 charades cards, $4). Party games for the screen: <a href="https://hoanghoang290393.github.io/pocketfair/family-trivia-quiz/">family trivia quiz night</a>, <a href="https://hoanghoang290393.github.io/pocketfair/charades-generator/">charades on your phone</a>, and more <a href="https://hoanghoang290393.github.io/pocketfair/">free games for kids and families on Pocketfair</a>. Got a 3D printer? <a href="https://hoanghoang290393.github.io/macappkit-3d/">3D-printable Christmas &amp; Lunar New Year ornaments</a> (one snowflake free).</p>
<p>Also: <a href="{BASE}">Cozy Critters Christmas sticker pack</a> (24 printable + digital stickers, $4).</p>
<footer>Cozy Critters by MacAppKit · Payments by Polar (merchant of record) · No cookies, no tracking.</footer></main></body></html>"""
open(os.path.join(D, "index.html"), "w").write(page); print("hub ok")
