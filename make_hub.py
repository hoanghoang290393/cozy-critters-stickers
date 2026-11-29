"""Hub page /free-christmas-printables-for-kids/ : lists every free sample (no sign-up) + paid sets + bundle."""
from shared import *
import html, os
URL = BASE + "free-christmas-printables-for-kids/"
E = os.environ.get
D = os.path.join(H, "docs", "free-christmas-printables-for-kids"); os.makedirs(D, exist_ok=True)
TITLE = "Free Christmas Printables for Kids – Coloring Page, Bingo Cards, Gift Tags (PDF)"
DESC = "Free cute Christmas printables for kids, no sign-up: a coloring page, 2 picture bingo cards and 3 gift tags. Print at home on Letter or A4."
items = [
    ("Free Christmas coloring page", "One full-page critter coloring sheet with thick, simple lines – good for ages 3–8.",
     "/christmas-coloring-pages/free-christmas-coloring-page.pdf", "/christmas-coloring-pages/img/page.jpg",
     "/christmas-coloring-pages/", "All 16 coloring pages – $3", E("BUY2", "#")),
    ("2 free Christmas picture bingo cards", "Picture-only bingo, so kids who can't read yet can play. Try 2 cards before a class party.",
     "/christmas-bingo-printable/free-christmas-bingo-cards.pdf", "/christmas-bingo-printable/img/bingo.jpg",
     "/christmas-bingo-printable/", "30 cards + calling cards + memory game – $4", E("BUY4", "#")),
    ("3 free Christmas gift tags", "To/From tags with cozy animals. Print on card stock, cut, punch and tie on.",
     "/christmas-gift-tags/free-christmas-gift-tags.pdf", "/christmas-gift-tags/img/sheet.jpg",
     "/christmas-gift-tags/", "All 30 gift tags – $3", E("BUY3", "#")),
]
faq = [("Are these really free?", "Yes. Click the button and the PDF downloads – no email, no account, no watermark."),
       ("What paper size?", "The free PDFs print on US Letter and A4 (print at 100% / actual size)."),
       ("Can teachers use them in class?", "Yes, print as many copies as you need for your own classroom or family."),
       ("Who made them?", "The critter artwork was generated with an open AI image model (Z-Image Turbo) and laid out into printables with scripts. Original designs, no licensed characters.")]
keys, names = die_cuts()
cards = "".join(f'''<article class="prod"><div class="photo"><img loading="lazy" src="{img}" alt="{html.escape(t)}"></div><h3>{html.escape(t)}</h3><p>{html.escape(d)}</p>
<div class="foot"><span class="free" style="margin:0;padding:6px 10px;border-radius:12px"><b class="t" style="font-size:.7rem">Free</b></span><a class="btn pine" href="{pdf}" download>Download free PDF</a></div>
<p class="more">Want more? <a href="{page}">{html.escape(label)}</a> · <a href="{buy}">buy now</a></p></article>''' for t, d, pdf, img, page, label, buy in items)
body = f'''<div class="wrap"><section class="hero" style="grid-template-columns:1.2fr .8fr"><div><span class="eyebrow">No sign-up, no email</span><h1>Free Christmas printables for kids</h1>
<p class="lede">Three cozy-critter printables you can download right now. Print at home for a class party, a rainy December afternoon or the kids' table at Christmas dinner.</p></div>
<div style="position:relative;height:200px">{die("fox-lantern", names, "position:absolute;width:42%;left:4%;top:0", False)}{die("penguin-gingerbread", names, "position:absolute;width:42%;left:48%;top:10px", False)}</div></section>
<section class="shelf" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));margin-top:10px">{cards}</section>
{bundle_block()}
<section class="sheet pine"><h2>Free tools for the party</h2>{tools_block()}</section>
<section class="sheet"><h2>Questions</h2>{faq_html(faq)}
<p style="margin-top:18px">Party games on paper: the <a href="https://buy.polar.sh/polar_cl_4e4fhGzYPdjMZvdtDWkCdpmnU1Dq3MJ2HsXyF1eNumG">Party Night Card Pack</a> (240 printable trivia cards + 320 charades cards, $4). Party games for the screen: <a href="https://play.macappkit.com/family-trivia-quiz/">family trivia quiz night</a>, <a href="https://play.macappkit.com/charades-generator/">charades on your phone</a>, and more <a href="https://play.macappkit.com/">free games on Pocketfair</a>. Got a 3D printer? <a href="https://3d.macappkit.com/">3D-printable Christmas &amp; Lunar New Year ornaments</a> (one snowflake free).</p>
<p>Also: <a href="/">Cozy Critters Christmas sticker pack</a> (24 printable + digital stickers, $4).</p></section></div>'''
open(os.path.join(D, "index.html"), "w").write(page(TITLE, DESC, URL, BASE + "img/bundle.jpg", body, faq_ld(faq), "/free-christmas-printables-for-kids/")); print("hub ok")
