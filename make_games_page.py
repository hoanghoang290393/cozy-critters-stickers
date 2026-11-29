"""Sub-page /christmas-bingo-printable/ : 2 free bingo cards + paid party games pack (BUY4)."""
from shared import *
import os, shutil
from PIL import Image
URL = BASE + "christmas-bingo-printable/"
BUY = E("BUY4", "#")
D = os.path.join(H, "docs", "christmas-bingo-printable"); GB = os.path.join(H, "..", "games", "build")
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
keys, names = die_cuts()
frame = '<div class="frame" style="--r:-1.5deg"><img src="img/hero.jpg" alt="Three different Christmas picture bingo cards with cute animals" width="1500" height="1000"></div>'
peek = die("owl-gift", names, "position:absolute;width:28%;right:-3%;bottom:-6%;z-index:2") + die("penguin-gingerbread", names, "position:absolute;width:24%;left:-3%;top:-2%;z-index:2")
sections = ('<h3 style="margin-top:26px">How to play</h3><ol class="steps"><li>Give everyone a card and some markers (buttons, candy, or a crayon).</li><li>Cut out the calling cards, shuffle, and read one out at a time.</li>'
  '<li>Players mark the matching picture. First to get five in a row (across, down or diagonal) shouts "Bingo!"</li><li>Check against the caller\'s checklist and hand out a treat.</li></ol>'
  '<div class="two" style="margin-top:24px"><div class="frame" style="--r:1.5deg"><img loading="lazy" src="img/bingo.jpg" alt="Christmas critter bingo card with 24 animal pictures and a free centre square" width="850" height="1100"></div>'
  '<div><h3>Bonus: memory match</h3><p>24 pairs of critter cards plus card backs, for the quiet moments between rounds.</p><div class="frame" style="--r:-2deg;max-width:300px"><img loading="lazy" src="img/memory.jpg" alt="Printable Christmas memory match game cards" width="850" height="1100"></div></div></div>'
  '<p style="margin-top:20px">Want word bingo with your own list? Try the <a href="/bingo-card-generator/">free bingo card generator</a>.</p>')
open(os.path.join(D, "index.html"), "w").write(product_page(path="christmas-bingo-printable/", title=TITLE, desc=DESC, og=URL + "img/hero.jpg",
    h1="Christmas picture bingo: 30 cute animal cards to print",
    lede="A Christmas party game that works for 3-year-olds and grandparents alike: pictures instead of numbers, every card different, plus a memory match game for the quiet moments.",
    media=frame, peek=peek, price="$4", buy=BUY, buy_label="Get the full set", pills=["30 unique cards", "Memory game", "Letter + A4"],
    free=("Free bingo cards (PDF)", "free-christmas-bingo-cards.pdf", "<p style='margin:.3em 0'>2 cards to try now. No email, no sign-up.</p>"),
    has=["30 unique 5×5 bingo cards (24 animals + free centre)", "Calling cards to cut and draw", "Caller's checklist", "Memory match game: 24 pairs + card backs", "Pages are 8.27 × 11 in: 100% on Letter and A4"],
    sections=sections, faq=faq, cross=cross_links("/christmas-bingo-printable/")))
print("games page ok")
