"""Sub-page /christmas-gift-tags/ : 3 free tags (PDF) + paid pack (BUY3). Rewrites sitemap with all pages."""
from shared import *
import os, shutil
from PIL import Image
URL = BASE + "christmas-gift-tags/"
BUY = E("BUY3", "#")
D = os.path.join(H, "docs", "christmas-gift-tags"); TB = os.path.join(H, "..", "tags", "build")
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
keys, names = die_cuts()
frame = '<div class="frame" style="--r:2deg;max-width:380px"><img src="img/sheet.jpg" alt="Printable sheet of 9 Christmas animal gift tags with To and From lines" width="850" height="1100"></div>'
peek = die("capybara-cocoa", names, "position:absolute;width:34%;left:-5%;bottom:-2%;z-index:2") + die("sloth-wreath", names, "position:absolute;width:26%;right:-2%;top:0;z-index:2")
sections = f'<h3 style="margin-top:26px">Both tag styles</h3><div class="frame" style="--r:-.6deg;max-width:none;margin-top:18px"><img loading="lazy" src="img/all.jpg" alt="Christmas gift tags in To/From and Merry Christmas styles" width="{aw}" height="{ah}"></div><p>Organizing a gift exchange? Use the <a href="/secret-santa-generator/">free Secret Santa generator</a> or run a swap with the <a href="/white-elephant-generator/">free White Elephant generator</a>.</p>'
open(os.path.join(D, "index.html"), "w").write(product_page(path="christmas-gift-tags/", title=TITLE, desc=DESC, og=URL + "img/all.jpg",
    h1="Cute printable Christmas gift tags: 30 cozy animal tags",
    lede='A capybara with cocoa, a cat tangled in the lights, a sloth in a wreath, a duck in a snow globe and more, each with "To / From" lines or a "Merry Christmas" greeting. Print, cut, punch, tie.',
    media=frame, peek=peek, price="$3", buy=BUY, buy_label="Get all 30 tags", pills=["30 tags", "2.5 × 3.5 in", "Letter + A4 PDF"],
    free=("Free gift tags (PDF)", "free-christmas-gift-tags.pdf", "<p style='margin:.3em 0'>A sample sheet of 3 tags to print now. No email, no sign-up.</p>"),
    has=["30 tags: 15 animal designs in two styles", "To/From lines and Merry Christmas versions", "US Letter PDF, 9 tags per page, 300 dpi", "A4 PDF, 9 tags per page, 300 dpi", "Punch-hole circle at the top of every tag", "OK for up to 500 tags a year on things you sell"],
    sections=sections, faq=faq, cross=cross_links("/christmas-gift-tags/")))
print("tags page ok")
