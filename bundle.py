"""Shared 'all 4 sets' bundle box (BUY5) inserted on every page."""
import os, shutil
BASE = "https://hoanghoang290393.github.io/cozy-critters-stickers/"
H = os.path.dirname(os.path.abspath(__file__))
B5 = os.environ.get("BUY5", "")
if B5:
    os.makedirs(os.path.join(H, "docs", "img"), exist_ok=True)
    shutil.copy(os.path.join(H, "..", "ph", "bundle", "bundle.jpg"), os.path.join(H, "docs", "img", "bundle.jpg"))
BUNDLE = (f'<div style="margin:2em 0;padding:1.2em;border:2px dashed #9b2c2c;border-radius:14px;background:#fffaf2">'
          f'<h2 style="margin-top:0">Want everything? Get all 4 sets for $9</h2>'
          f'<img loading="lazy" src="{BASE}img/bundle.jpg" alt="Cozy Critters Christmas printables bundle: stickers, coloring pages, gift tags, bingo" style="width:100%;border-radius:10px">'
          f'<p>24 stickers + 16 coloring pages + 30 gift tags + 30 bingo cards with calling cards and a memory game – <b>$9 instead of $14</b>. One checkout, instant download.</p>'
          f'<p><a class="btn" href="{B5}">Get the bundle – $9</a></p></div>') if B5 else ""
