"""Home page = shop front for the Cozy Critters Christmas Sticker Pack + the whole shelf + free tools. BUY comes from links.env."""
import html, json, os, shutil
from shared import *
from bundle import BUNDLE  # noqa: F401  (kept for compatibility; bundle is rendered by shared.bundle_block)
BUY, BUY2, BUY3, BUY4 = (E(k, "#") for k in ("BUY", "BUY2", "BUY3", "BUY4"))
meta = json.load(open(os.path.join(P, "meta.json")))
n = len([k for k in meta if os.path.exists(os.path.join(P, "build", "png", k + ".png"))])
os.makedirs(os.path.join(D, "img"), exist_ok=True)
for f in ("all.jpg", "hero.jpg", "sheet.jpg"):
    shutil.copy(os.path.join(P, "build", "preview", f), os.path.join(D, "img", f))
for src, dst in ((("color", "build", "preview", "page.jpg"), "shelf-color.jpg"), (("tags", "build", "preview", "sheet.jpg"), "shelf-tags.jpg"), (("games", "build", "preview", "bingo.jpg"), "shelf-bingo.jpg")):
    shutil.copy(os.path.join(P, *src), os.path.join(D, "img", dst))
keys, names = die_cuts()
TITLE = f"Cozy Critters Christmas Sticker Pack – {n} Printable & Digital Stickers (PNG + PDF)"
DESC = f"{n} cute Christmas animal stickers: transparent PNGs for GoodNotes and digital planners, plus print-and-cut sheets (Letter + A4). $4 instant download."
faq = [("What do I get?", f"{n} transparent PNG stickers (2000×2000 px) and two printable PDF sheets (US Letter and A4, 300 dpi), in one ZIP."),
       ("Can I use them in GoodNotes or Notability?", "Yes. Import the PNGs as images or add them to your sticker collection; the background is transparent."),
       ("Can I print them?", "Yes. Print the PDF on sticker paper at 100% scale and cut around each sticker, by hand or with a cutting machine."),
       ("Were they made with AI?", "Yes. The designs were generated with the open Z-Image Turbo model and cleaned up by scripts. They are original – no characters, brands or trademarks."),
       ("Can I sell things with them?", "You can use them on up to 200 handmade items you sell (cards, gift tags) as part of a larger product. Reselling the files or uploading them to print-on-demand sites is not allowed."),
       ("Refunds?", "Within 14 days – reply to your Polar receipt email.")]
hero_keys = ["fox-lantern", "duck-snowglobe", "capybara-cocoa", "cat-tangled-lights", "axolotl-cocoa", "sloth-wreath"]
pos = ["left:0;top:2%", "left:50%;top:0", "left:4%;top:34%;width:48%", "left:44%;top:30%;width:50%", "left:0;top:63%;width:40%", "left:52%;top:62%;width:42%"]
collage = "".join(die(k, names, f"position:absolute;{p}", lazy=False).replace('class="die"', 'class="die" ') for k, p in zip(hero_keys, pos))
wall = "".join(die(k, names) for k in keys)
def item(img, h, d, has, price, buy, label, more, cover=False, badge=""):
    return (f'<article class="prod">{f"<span class=badge>{badge}</span>" if badge else ""}<div class="photo{" cover" if cover else ""}"><img loading="lazy" src="{img}" alt="{html.escape(h)}"></div>'
            f'<h3>{h}</h3><p>{d}</p><ul>{"".join(f"<li>{x}</li>" for x in has)}</ul>'
            f'<div class="foot">{pricetag(price)}<span><a class="btn" href="{buy}">{label}</a></span></div><p class="more"><a href="{more}">See details and free sample</a></p></article>')
shelf = (item("/img/hero.jpg", "Christmas Sticker Pack", "Cozy animals with hot cocoa, snow globes and tangled lights. Stick them in a planner or on a gift.", [f"{n} transparent PNGs, 2000 px", "Print-and-cut sheets, Letter + A4", "For GoodNotes, Notability, Cricut"], "$4", BUY, "Buy stickers", "#stickers", badge="This page")
         + item("/img/shelf-color.jpg", "Coloring Pages", "Bold, simple outlines made for small hands: one critter scene per page.", ["16 pages, Letter + A4 PDF", "Each page also as a PNG", "Classroom printing OK"], "$3", BUY2, "Buy coloring pages", "/christmas-coloring-pages/", badge="1 page free")
         + item("/img/shelf-tags.jpg", "Gift Tags", "Cocoa-sipping capybaras and sloths in wreaths, ready to punch and tie on.", ["30 tags, 2.5 × 3.5 in", "To/From and Merry Christmas styles", "Letter + A4, 9 tags per page"], "$3", BUY3, "Buy gift tags", "/christmas-gift-tags/", badge="3 tags free")
         + item("/img/shelf-bingo.jpg", "Picture Bingo and Memory Game", "A party game that works for 3-year-olds and grandparents alike.", ["30 unique picture cards", "Calling cards and caller's checklist", "24-pair memory match game"], "$4", BUY4, "Buy bingo set", "/christmas-bingo-printable/", badge="2 cards free"))
body = f"""<div class="wrap"><section class="hero"><div><span class="eyebrow">Printable and digital Christmas stickers</span>
<h1>{n} cozy Christmas critters, ready to print or stick in your planner</h1>
<p class="lede">An axolotl with hot cocoa, a duck in a snow globe, a cat tangled in the lights, a corgi in antlers and more. Transparent PNGs for digital planners plus print-and-cut sheets for sticker paper.</p>
<div class="pills"><span class="pill">{n} PNG stickers · 2000 px</span><span class="pill">Letter + A4 PDF sheets</span><span class="pill">GoodNotes · Notability · Cricut</span></div>
<div class="buy">{pricetag("$4")}<a class="btn" href="{BUY}">Download the pack</a><a class="btn ghost" href="#shelf">Browse the shelf</a></div></div>
<div class="collage" role="img" aria-label="Six of the Christmas animal stickers">{collage}</div></section>
<section class="sheet" id="stickers"><span class="tape"></span><span class="eyebrow">The sticker pack</span><h2>Every sticker in the pack</h2>
<p class="lede">All {n} critters, die-cut with a white border the way they look on a real sticker sheet. No account needed: one ZIP with everything.</p>
<div class="wall">{wall}</div>
<div class="two" style="margin-top:30px"><div><h3>What's inside the ZIP</h3><ul class="has"><li>{n} transparent PNG stickers, 2000 × 2000 px</li><li>Printable sheet, US Letter, 300 dpi</li><li>Printable sheet, A4, 300 dpi</li><li>Simple license for personal use and small handmade shops</li></ul>
<div class="buy">{pricetag("$4")}<a class="btn" href="{BUY}">Download the pack</a></div></div>
<div class="frame"><img loading="lazy" src="/img/sheet.jpg" alt="Printable sticker sheet, US Letter" width="850" height="1100"></div></div></section>
<section class="sheet" id="shelf"><span class="tape"></span><span class="eyebrow">The shelf</span><h2>More cozy critters to print</h2>
<p class="lede">Same characters, four different ways to use them. Three of them have a free sample you can download right now, no email needed.</p>
<div class="shelf">{shelf}</div></section>
{bundle_block()}
<section class="sheet pine" id="tools"><span class="eyebrow" style="background:none;color:#fff;border-color:#fff9">Free tools</span><h2>Party tools that run in your browser</h2>
<p style="max-width:40em">Free, no sign-up, nothing uploaded. Handy for the class party, the office swap and the family gift exchange.</p>{tools_block()}
<p style="margin-top:18px">Looking for the free printables? <a href="/free-christmas-printables-for-kids/">Free Christmas printables for kids</a> has all the samples in one place. Free games for kids and family night: <a href="https://play.macappkit.com/">Pocketfair</a>.</p></section>
<section class="sheet"><h2>Questions</h2>{faq_html(faq)}</section></div>"""
open(os.path.join(D, "index.html"), "w").write(page(TITLE, DESC, BASE, BASE + "img/hero.jpg", body, faq_ld(faq)))
open(os.path.join(D, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
open(os.path.join(D, "sitemap.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{BASE}</loc></url></urlset>\n')
print("site ok", n)
