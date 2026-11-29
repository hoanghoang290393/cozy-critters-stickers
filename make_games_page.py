"""Sub-page /christmas-bingo-printable/ : 2 free bingo cards + paid party games pack (BUY4)."""
from bundle import BUNDLE
import html, json, os, shutil
from PIL import Image
BASE = "https://hoanghoang290393.github.io/cozy-critters-stickers/"
URL = BASE + "christmas-bingo-printable/"
BUY = os.environ.get("BUY4", "#")
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "docs", "christmas-bingo-printable"); GB = os.path.join(H, "..", "games", "build")
os.makedirs(os.path.join(D, "img"), exist_ok=True)
for f in ("hero.jpg", "bingo.jpg", "memory.jpg"):
    shutil.copy(os.path.join(GB, "preview", f), os.path.join(D, "img", f))
shutil.copy(os.path.join(GB, "free-christmas-bingo-cards.pdf"), os.path.join(D, "free-christmas-bingo-cards.pdf"))
TITLE = "Christmas Picture Bingo Printable – 30 Cute Animal Cards + Memory Game (PDF)"
DESC = "Printable Christmas picture bingo for kids, classrooms and family parties: 30 unique cards, calling cards and a memory match game. 2 cards free, full set $4."
faq = [("Is it good for kids who can't read yet?", "Yes. Every square is a picture with a short name under it, so pre-readers can play by matching pictures."),
       ("How many players?", "Up to 30 – every card is different, so there's one winner at a time. Print extra copies of cards for bigger groups."),
       ("What's included?", "30 unique 5×5 bingo cards (24 animals + a free centre), calling cards to cut and draw, a caller's checklist, and a memory match game (24 pairs + card backs)."),
       ("Letter or A4?", "The pages are 8.27 × 11 in, which prints at 100% on both US Letter and A4 without cutting anything off."),
       ("Can teachers use it?", "Yes – print as many copies as you need for your own class, party, library or after-school group. Please don't share the files online."),
       ("Were the pictures made with AI?", "Yes. The art was generated with the open Z-Image Turbo model, then cleaned and laid out by scripts. Original designs – no characters, brands or trademarks."),
       ("Refunds?", "Within 14 days – reply to your Polar receipt email.")]
ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}) + "</script>"
page = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(TITLE)}</title><meta name="description" content="{html.escape(DESC)}"><link rel="canonical" href="{URL}">
<meta property="og:title" content="{html.escape(TITLE)}"><meta property="og:description" content="{html.escape(DESC)}"><meta property="og:image" content="{URL}img/hero.jpg"><meta name="twitter:card" content="summary_large_image">
{ld}<style>
body{{margin:0;background:#FFF8F0;color:#33241E;font:17px/1.6 "Avenir Next","Trebuchet MS",sans-serif}}.w{{max-width:920px;margin:0 auto;padding:0 18px}}
h1{{font-family:Georgia,serif;font-size:2.2rem;line-height:1.15;color:#B03028;margin:.8em 0 .3em}}h2{{font-family:Georgia,serif;color:#2F5D46;margin-top:2em}}
.btn{{display:inline-block;background:#B03028;color:#fff;text-decoration:none;font-weight:700;padding:14px 28px;border-radius:12px;box-shadow:0 4px 0 #7A1D17;margin:4px 6px 4px 0}}
.ghost{{background:#fff;color:#2F5D46;box-shadow:0 4px 0 #cfe0d5}}img{{max-width:100%;height:auto;border-radius:12px;display:block}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:22px;align-items:center}}@media(max-width:700px){{.two{{grid-template-columns:1fr}}}}
ol li{{margin:.3em 0}}details{{border-bottom:1px dashed #e6c9b8;padding:.5em 0}}summary{{font-weight:700;cursor:pointer}}footer{{margin:3em 0 2em;font-size:.85rem;color:#7d6a5c}}a{{color:#2F5D46}}
</style></head><body><main class="w">
<h1>Christmas picture bingo – 30 cute animal cards to print</h1>
<p>A Christmas party game that works for 3-year-olds and grandparents alike: pictures instead of numbers, every card different, plus a memory match game for the quiet moments.</p>
<img src="img/hero.jpg" alt="Three different Christmas picture bingo cards with cute animals" width="1500" height="1000">
<div class="two" style="margin-top:22px"><img src="img/bingo.jpg" alt="Christmas critter bingo card with 24 animal pictures and a free centre square" width="850" height="1100">
<div><h2 style="margin-top:0">2 free cards</h2><p>Try it now – no email, no sign-up.</p>
<p><a class="btn ghost" href="free-christmas-bingo-cards.pdf" download>Free bingo cards (PDF)</a></p>
<h2>Full party set</h2><p>30 unique cards · calling cards · caller's checklist · memory game · prints on Letter and A4.</p>
<p><a class="btn" href="{BUY}">Get the full set – $4</a></p></div></div>
<h2>How to play</h2><ol><li>Give everyone a card and some markers (buttons, candy, or a crayon).</li><li>Cut out the calling cards, shuffle, and read one out at a time.</li><li>Players mark the matching picture. First to get five in a row – across, down or diagonal – shouts "Bingo!"</li><li>Check against the caller's checklist and hand out a treat.</li></ol>
<h2>Bonus: memory match</h2><img loading="lazy" src="img/memory.jpg" alt="Printable Christmas memory match game cards" width="850" height="1100" style="max-width:420px">
<h2>Questions</h2>{''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q, a in faq)}
{BUNDLE}
<p>Want word bingo with your own list? Try the <a href="{BASE}bingo-card-generator/">free bingo card generator</a>.</p>
<p style="margin-top:1.5em"><a class="btn" href="{BUY}">Get the full set – $4</a> <a class="btn ghost" href="{BASE}christmas-coloring-pages/">Coloring pages →</a> <a class="btn ghost" href="{BASE}christmas-gift-tags/">Gift tags →</a></p>
<footer>Cozy Critters by MacAppKit · Payments by Polar (merchant of record) · No cookies, no tracking.</footer></main>
<script>if(new URLSearchParams(location.search).get("thanks")){{var b=document.createElement("div");b.style.cssText="position:sticky;top:0;background:#2F5D46;color:#fff;padding:14px;text-align:center;font-weight:700";b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too).";document.body.prepend(b)}}</script>
</body></html>"""
open(os.path.join(D, "index.html"), "w").write(page)
print("games page ok")
