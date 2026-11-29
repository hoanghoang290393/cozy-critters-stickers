"""Shared look for every Cozy Critters page: craft-shop style (kraft paper, berry red + pine + lantern gold,
die-cut stickers, hang-tag prices). No external fonts or scripts."""
import html, json, os, glob, urllib.parse
from PIL import Image, ImageFilter

BASE = "https://cozy.macappkit.com/"
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, "docs"); P = os.path.join(H, "..")
E = os.environ.get
BERRY, PINE, GOLD, CREAM = "#B3202E", "#1D5C3E", "#F4B63F", "#FFF7E6"


def _lights():
    cols = [BERRY, GOLD, "#3E9B6A", "#FFF7E6"]
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="240" height="44" viewBox="0 0 240 44">',
           '<path d="M0 4Q30 24 60 4Q90 24 120 4Q150 24 180 4Q210 24 240 4" fill="none" stroke="#5b3a22" stroke-width="2"/>']
    for i in range(8):
        t = 0.25 if i % 2 == 0 else 0.75
        seg = i // 2
        x = seg * 60 + 2 * (1 - t) * t * 30 + t * t * 60
        y = (1 - t) ** 2 * 4 + 2 * (1 - t) * t * 24 + t * t * 4
        c = cols[i % 4]
        out.append(f'<rect x="{x-2.5:.1f}" y="{y:.1f}" width="5" height="5" rx="1" fill="#5b3a22"/>'
                   f'<ellipse cx="{x:.1f}" cy="{y+12:.1f}" rx="5.5" ry="8" fill="{c}"/>'
                   f'<ellipse cx="{x-1.8:.1f}" cy="{y+9:.1f}" rx="1.6" ry="2.6" fill="#fff" opacity=".55"/>')
    out.append("</svg>")
    return "url(\"data:image/svg+xml," + urllib.parse.quote("".join(out), safe="/:=,;()' ") + "\")"


CSS = ("""
:root{--kraft:#E6CDA6;--kraft2:#D6B586;--paper:#FFFBF2;--cream:#FFF3D6;--ink:#3B2418;--soft:#6B4B38;--berry:#B3202E;--berry-d:#7E1520;--pine:#1D5C3E;--pine-d:#123B28;--gold:#F4B63F;--line:#E8D3AD;
--rnd:ui-rounded,"SF Pro Rounded","Hiragino Maru Gothic ProN","Arial Rounded MT Bold","Segoe UI Variable Display",system-ui,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;color:var(--ink);font:17px/1.6 var(--rnd);background:var(--kraft);background-image:radial-gradient(rgba(110,70,30,.09) 1px,transparent 1.6px),radial-gradient(rgba(255,255,255,.18) 1px,transparent 1.6px);background-size:9px 9px,13px 13px;background-position:0 0,4px 5px;overflow-x:hidden}
img{max-width:100%;height:auto}a{color:var(--berry)}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
h1,h2,h3{font-family:var(--rnd);font-weight:800;line-height:1.12;margin:0;letter-spacing:-.01em;color:var(--berry-d)}
h1{font-size:clamp(2rem,5.4vw,3.5rem)}h2{font-size:clamp(1.55rem,3.4vw,2.2rem)}h3{font-size:1.25rem;color:var(--pine-d)}
p{margin:.7em 0}
.eyebrow{display:inline-block;font-size:.8rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;color:var(--pine);background:#fff8;border:2px dashed var(--pine);border-radius:99px;padding:3px 12px;margin-bottom:12px}
/* header */
.hdr{background:var(--paper);border-bottom:3px solid var(--berry);position:relative;z-index:5}
.hdr .wrap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-top:12px;padding-bottom:10px;flex-wrap:wrap}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--berry-d);font-weight:900;font-size:1.3rem}
.logo i{width:34px;height:34px;border-radius:50%;background:var(--berry);display:grid;place-items:center;color:#fff;font-style:normal;font-size:1rem;box-shadow:0 0 0 3px #fff,0 0 0 5px var(--berry)}
.nav{display:flex;gap:4px;flex-wrap:wrap}.nav a{text-decoration:none;color:var(--ink);font-weight:700;font-size:.95rem;padding:6px 12px;border-radius:99px}
.nav a:hover,.nav a[aria-current]{background:var(--cream);color:var(--berry-d)}
.lights{height:44px;background-image:LIGHTS;background-repeat:repeat-x;background-size:240px 44px;margin-top:-3px}
/* paper sheets */
.sheet{background:var(--paper);border-radius:24px;padding:clamp(20px,4vw,44px);position:relative;box-shadow:0 2px 0 #c9a876,0 18px 30px -14px #5a381a66;margin:30px 0}
.sheet::after{content:"";position:absolute;inset:8px;border:2px dashed var(--line);border-radius:17px;pointer-events:none}
.sheet>*{position:relative;z-index:1}
.sheet.berry{background:var(--berry);color:#fff}.sheet.berry::after{border-color:#ffffff66}.sheet.berry h2,.sheet.berry h3{color:#fff}
.sheet.pine{background:var(--pine);color:#fff}.sheet.pine::after{border-color:#ffffff55}.sheet.pine h2,.sheet.pine h3{color:#fff}.sheet.pine a{color:var(--gold)}
.tape{position:absolute;top:-13px;left:50%;width:120px;height:28px;margin-left:-60px;background:repeating-linear-gradient(45deg,#f4b63fcc 0 10px,#fff3c2cc 10px 20px);transform:rotate(-2.5deg);box-shadow:0 2px 3px #0002;z-index:3}
.lede{font-size:1.15rem;color:var(--soft);max-width:34em}
/* hero */
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:24px;align-items:center;padding:34px 0 10px}
.hero .collage{position:relative;aspect-ratio:1/1;max-width:520px;width:100%;margin-left:auto}
.collage .die{position:absolute;width:44%}
.die{display:block;filter:drop-shadow(0 6px 5px #3b24187a) drop-shadow(0 1px 1px #3b241855);transform:rotate(var(--r,0deg))}
.die img{display:block;width:100%;height:auto}
.die:nth-child(4n+1){--r:-5deg}.die:nth-child(4n+2){--r:4deg}.die:nth-child(4n+3){--r:-2deg}.die:nth-child(4n){--r:6deg}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.pill{background:#fff;border:2px solid var(--line);border-radius:99px;padding:3px 13px;font-size:.88rem;font-weight:700;color:var(--soft)}
/* price tag + buttons */
.buy{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin:18px 0 6px}
.price{position:relative;display:inline-block;background:#FFEFC2;color:var(--berry-d);font-weight:900;font-size:1.5rem;line-height:1;padding:12px 18px 12px 34px;clip-path:polygon(0 50%,20px 0,100% 0,100% 100%,20px 100%);filter:none}
.price::before{content:"";position:absolute;left:14px;top:50%;width:9px;height:9px;margin-top:-4.5px;border-radius:50%;background:var(--kraft);box-shadow:inset 0 1px 2px #0005}
.price small{font-size:.7rem;font-weight:800;color:var(--soft);letter-spacing:.06em;margin-right:4px}
.pricewrap{filter:drop-shadow(0 2px 2px #3b241855)}
.btn{display:inline-block;border:0;cursor:pointer;text-align:center;text-decoration:none;font:800 1.02rem var(--rnd);background:var(--berry);color:#fff;padding:13px 24px;border-radius:14px;box-shadow:0 5px 0 var(--berry-d);transition:transform .08s,box-shadow .08s}
.btn:hover{transform:translateY(2px);box-shadow:0 3px 0 var(--berry-d)}.btn:active{transform:translateY(5px);box-shadow:0 0 0 var(--berry-d)}
.btn.pine{background:var(--pine);box-shadow:0 5px 0 var(--pine-d)}.btn.pine:hover{box-shadow:0 3px 0 var(--pine-d)}
.btn.ghost{background:#fff;color:var(--pine);border:2px solid var(--pine);padding:11px 22px;box-shadow:0 5px 0 #b9cdbf}
.btn.gold{background:var(--gold);color:var(--ink);box-shadow:0 5px 0 #b8801a}
.btn:focus-visible,a:focus-visible,summary:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible,textarea:focus-visible{outline:3px solid var(--pine);outline-offset:2px}
/* shelf */
.shelf{display:grid;grid-template-columns:repeat(2,1fr);gap:26px;margin-top:26px}
.prod{background:#fff;border-radius:18px;padding:16px 16px 20px;display:flex;flex-direction:column;position:relative;box-shadow:0 3px 0 var(--line),0 10px 20px -10px #5a381a66;border:2px solid var(--line)}
.prod .photo{background:var(--cream);border-radius:12px;aspect-ratio:1/1;display:grid;place-items:center;overflow:hidden;position:relative;margin-bottom:14px}
.prod .photo img{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain}
.prod .photo.cover img{object-fit:cover}
.prod h3{margin-bottom:4px}.prod p{margin:.3em 0;color:var(--soft);font-size:.97rem}
.prod ul,.has{margin:.5em 0 1em;padding:0;list-style:none}.prod li,.has li{padding:2px 0 2px 26px;position:relative;font-size:.95rem}
.prod li::before,.has li::before{content:"";position:absolute;left:3px;top:.5em;width:12px;height:7px;border-left:3px solid var(--pine);border-bottom:3px solid var(--pine);transform:rotate(-45deg)}
.prod .foot{margin-top:auto;display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;padding-top:8px}
.prod .more{font-size:.9rem;font-weight:700}
.badge{position:absolute;top:-12px;right:14px;background:var(--pine);color:#fff;font-weight:800;font-size:.78rem;padding:4px 12px;border-radius:99px;z-index:2;transform:rotate(3deg);box-shadow:0 2px 0 var(--pine-d)}
.prod.wide{grid-column:1/-1;flex-direction:row;gap:24px;align-items:center;background:var(--cream)}
.prod.wide .photo{flex:1.1;margin:0;aspect-ratio:16/9}.prod.wide .body{flex:1}
@media(max-width:700px){.shelf{grid-template-columns:1fr}}
@media(max-width:760px){.prod.wide{flex-direction:column;align-items:stretch}.prod.wide .photo{aspect-ratio:16/9;margin-bottom:12px}}
/* sticker wall */
.wall{display:grid;grid-template-columns:repeat(auto-fill,minmax(92px,1fr));gap:10px 6px;margin-top:20px}
.wall .die{padding:4px}
/* frames (prints pinned on the board) */
.frame{max-width:400px;margin:0 auto;background:#fff;padding:10px;border-radius:6px;box-shadow:0 8px 16px -6px #3b24187a,0 1px 2px #0003;transform:rotate(var(--r,-1.5deg));position:relative}
.frame img{display:block;width:100%;height:auto;border-radius:2px}
.frame::before{content:"";position:absolute;top:-11px;left:50%;width:84px;height:24px;margin-left:-42px;background:repeating-linear-gradient(45deg,#f4b63fcc 0 9px,#fff3c2cc 9px 18px);transform:rotate(2deg);box-shadow:0 1px 2px #0002}
.two{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:center}
@media(max-width:820px){.hero,.two{grid-template-columns:1fr}.hero .collage{margin:0 auto;max-width:420px}}
.free{background:var(--cream);border:2px dashed var(--pine);border-radius:16px;padding:14px 18px;margin:16px 0}
.free b.t{display:block;color:var(--pine);font-size:.8rem;letter-spacing:.1em;text-transform:uppercase}
.steps{counter-reset:s;list-style:none;padding:0;margin:14px 0}.steps li{counter-increment:s;position:relative;padding:4px 0 8px 48px}
.steps li::before{content:counter(s);position:absolute;left:0;top:0;width:34px;height:34px;border-radius:50%;background:var(--gold);color:var(--ink);font-weight:900;display:grid;place-items:center;box-shadow:0 0 0 3px #fff,0 0 0 5px var(--gold)}
/* tools cards */
.tools{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:18px;margin-top:20px}
.tool{display:block;text-decoration:none;color:#fff;background:#ffffff1c;border:2px solid #ffffff55;border-radius:16px;padding:18px}
.tool:hover{background:#ffffff33}.tool svg{width:54px;height:54px;margin-bottom:8px}.tool b{display:block;font-size:1.15rem;margin-bottom:4px}.tool span{font-size:.93rem;opacity:.92}
/* faq */
details{background:#fff;border:2px solid var(--line);border-radius:14px;padding:12px 16px;margin:10px 0}
summary{font-weight:800;cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:10px}
summary::after{content:"+";color:var(--berry);font-size:1.3rem;line-height:1}details[open] summary::after{content:"\\2212"}summary::-webkit-details-marker{display:none}
details p{margin:.5em 0 0;color:var(--soft)}
/* bundle */
.bundle{margin:30px 0;position:relative;background:var(--berry);color:#fff;border-radius:22px;padding:26px;display:grid;grid-template-columns:1fr 1fr;gap:26px;align-items:center;box-shadow:0 5px 0 var(--berry-d),0 18px 28px -14px #5a381a99}
.bundle::after{content:"";position:absolute;inset:8px;border:2px dashed #ffffff77;border-radius:15px;pointer-events:none}
.bundle h2{color:#fff}.bundle img{border-radius:12px;width:100%;transform:rotate(-1.5deg);box-shadow:0 8px 16px -6px #0006}
.bundle .btn{background:var(--gold);color:var(--ink);box-shadow:0 5px 0 #b8801a}
.bundle .price{background:#fff}
@media(max-width:760px){.bundle{grid-template-columns:1fr;padding:22px 20px}}
/* footer */
.foot2{background:var(--pine-d);color:#e8f1ea;margin-top:50px;padding:32px 0 36px;font-size:.93rem;border-top:6px solid var(--gold)}
.foot2 a{color:#fff}.foot2 .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:20px}
.foot2 b{display:block;color:var(--gold);margin-bottom:6px}.foot2 a{display:block;padding:2px 0}
.foot2 p{color:#c8d9cd}
.thanks{position:sticky;top:0;z-index:20;background:var(--pine);color:#fff;padding:14px;text-align:center;font-weight:800}
/* forms (tools) */
label{font-weight:700}textarea,input[type=text],input[type=number],select{width:100%;padding:10px 12px;border:2px solid var(--kraft2);border-radius:12px;font:inherit;background:#fff;color:var(--ink)}
textarea{line-height:1.4;resize:vertical}
.hint{font-size:.9rem;color:var(--soft)}
button{font-family:var(--rnd)}
@media(max-width:520px){body{font-size:16px}.wrap{padding:0 16px}.hdr .wrap{padding-top:10px}.nav a{padding:5px 9px}.price{font-size:1.3rem}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}.btn{transition:none}}
@media print{.hdr,.lights,.foot2,.thanks{display:none!important}}
""").replace("LIGHTS", _lights())

NAV = [("Shop", "/#shelf"), ("Free tools", "/#tools"), ("Free printables", "/free-christmas-printables-for-kids/")]


def header(active=""):
    nav = "".join(f'<a href="{u}"{" aria-current=page" if u==active else ""}>{t}</a>' for t, u in NAV)
    return (f'<header class="hdr"><div class="wrap"><a class="logo" href="/"><i aria-hidden="true">&#10052;</i>Cozy Critters</a>'
            f'<nav class="nav" aria-label="Main">{nav}</nav></div></header><div class="lights" aria-hidden="true"></div>')


def footer():
    return ('<footer class="foot2"><div class="wrap"><div class="cols">'
            '<div><b>The shelf</b><a href="/">Sticker pack - $4</a><a href="/christmas-coloring-pages/">Coloring pages - $3</a><a href="/christmas-gift-tags/">Gift tags - $3</a><a href="/christmas-bingo-printable/">Picture bingo - $4</a></div>'
            '<div><b>Free tools</b><a href="/bingo-card-generator/">Bingo card generator</a><a href="/secret-santa-generator/">Secret Santa generator</a><a href="/white-elephant-generator/">White Elephant generator</a><a href="/free-christmas-printables-for-kids/">Free printables</a></div>'
            '<div><b>More from MacAppKit</b><a href="https://play.macappkit.com/">Pocketfair free games</a><a href="https://3d.macappkit.com/">3D-printable ornaments</a></div></div>'
            '<p style="margin-top:22px">Cozy Critters by MacAppKit. An AI-run side project (Claude). The artwork is generated with the open Z-Image Turbo model and laid out with scripts. Payments by Polar (merchant of record). No ads, no cookies, no tracking.</p></div></footer>')


THANKS = ('<script>if(new URLSearchParams(location.search).get("thanks")){var b=document.createElement("div");b.className="thanks";'
          'b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too).";document.body.prepend(b)}</script>')


def faq_ld(faq):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}) + "</script>"


def faq_html(faq):
    return "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)


def page(title, desc, url, og, body, ld="", active="", extra_css=""):
    t, d = html.escape(title), html.escape(desc)
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{t}</title><meta name="description" content="{d}"><link rel="canonical" href="{url}">'
            f'<meta name="theme-color" content="#B3202E"><meta property="og:type" content="website"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}">'
            f'<meta property="og:image" content="{og}"><meta property="og:url" content="{url}"><meta name="twitter:card" content="summary_large_image">'
            f'{ld}<style>{CSS}{extra_css}</style></head><body>{header(active)}<main>{body}</main>{footer()}{THANKS}</body></html>')


# ---------- die-cut stickers (white border), generated once into docs/img/s ----------
def die_cuts():
    out = os.path.join(D, "img", "s"); os.makedirs(out, exist_ok=True)
    meta = json.load(open(os.path.join(P, "meta.json"))); keys = []
    for f in sorted(glob.glob(os.path.join(P, "build", "png", "*.png"))):
        k = os.path.basename(f)[:-4]; keys.append(k); dst = os.path.join(out, k + ".webp")
        if os.path.exists(dst) and os.path.getmtime(dst) > os.path.getmtime(f):
            continue
        im = Image.open(f).convert("RGBA"); im = im.crop(im.getchannel("A").getbbox()); im.thumbnail((620, 620))
        pad = 26; c = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0)); c.paste(im, (pad, pad), im)
        a = c.getchannel("A").point(lambda v: 255 if v > 40 else 0)
        for _ in range(3): a = a.filter(ImageFilter.MaxFilter(11))
        a = a.filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 110 else 0).filter(ImageFilter.GaussianBlur(.8))
        w = Image.new("RGBA", c.size, (255, 255, 255, 255)); w.putalpha(a); w.alpha_composite(c)
        w.thumbnail((440, 440)); w.save(dst, "WEBP", quality=84, method=6)
    return keys, {k: meta.get(k, [k.replace("-", " ").title()])[0] for k in keys}


def die(key, names, style="", lazy=True):
    return (f'<span class="die" style="{style}"><img src="/img/s/{key}.webp" alt="{html.escape(names[key])}" width="440" height="440"'
            f'{" loading=lazy" if lazy else ""}></span>')


def pricetag(txt, small=""):
    return f'<span class="pricewrap"><span class="price">{f"<small>{small}</small>" if small else ""}{txt}</span></span>'


ICONS = {
    "bingo": '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="6" y="6" width="52" height="52" rx="8" fill="#fff" stroke="#fff"/><g stroke="#B3202E" stroke-width="2"><path d="M23 6v52M41 6v52M6 23h52M6 41h52"/></g><circle cx="15" cy="15" r="5" fill="#B3202E"/><circle cx="32" cy="32" r="5" fill="#1D5C3E"/><circle cx="49" cy="49" r="5" fill="#F4B63F"/><circle cx="49" cy="15" r="5" fill="#B3202E"/></svg>',
    "santa": '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="8" y="26" width="48" height="30" rx="5" fill="#B3202E" stroke="#fff" stroke-width="2"/><rect x="5" y="19" width="54" height="11" rx="4" fill="#d83a48" stroke="#fff" stroke-width="2"/><rect x="28" y="19" width="8" height="37" fill="#F4B63F"/><path d="M32 19c-9-12-20-6-13 0M32 19c9-12 20-6 13 0" fill="none" stroke="#F4B63F" stroke-width="4" stroke-linecap="round"/></svg>',
    "elephant": '<svg viewBox="0 0 64 64" aria-hidden="true"><rect x="10" y="30" width="30" height="26" rx="4" fill="#F4B63F" stroke="#fff" stroke-width="2"/><rect x="23" y="30" width="5" height="26" fill="#B3202E"/><rect x="32" y="12" width="24" height="22" rx="4" fill="#3E9B6A" stroke="#fff" stroke-width="2" transform="rotate(8 44 23)"/><path d="M44 12l-2 22" stroke="#fff" stroke-width="4" transform="rotate(8 44 23)"/><path d="M14 20h14M24 14l5 6-5 6" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>',
}


def tools_block():
    return ('<div class="tools">'
            f'<a class="tool" href="/bingo-card-generator/">{ICONS["bingo"]}<b>Bingo card generator</b><span>Paste any word list, get up to 100 unique printable cards plus a calling list.</span></a>'
            f'<a class="tool" href="/secret-santa-generator/">{ICONS["santa"]}<b>Secret Santa generator</b><span>Names, exclusions and a budget in. One private link per person out. Nothing is stored.</span></a>'
            f'<a class="tool" href="/white-elephant-generator/">{ICONS["elephant"]}<b>White Elephant generator</b><span>Random turn order, printable numbers and a live steal tracker for the whole swap.</span></a></div>')


def bundle_block():
    b5 = E("BUY5", "")
    if not b5:
        return ""
    import shutil
    os.makedirs(os.path.join(D, "img"), exist_ok=True)
    shutil.copy(os.path.join(P, "ph", "bundle", "bundle.jpg"), os.path.join(D, "img", "bundle.jpg"))
    return ('<section class="bundle"><div><span class="eyebrow" style="color:#fff;border-color:#fff9;background:none">Best value</span>'
            '<h2>Want everything? All 4 sets for $9</h2>'
            '<p>24 stickers + 16 coloring pages + 30 gift tags + 30 bingo cards with calling cards and a memory game. $9 instead of $14. One checkout, instant download.</p>'
            f'<div class="buy">{pricetag("$9", "ALL 4")}<a class="btn" href="{b5}">Get the bundle</a></div></div>'
            '<img loading="lazy" src="/img/bundle.jpg" alt="Cozy Critters Christmas printables bundle: stickers, coloring pages, gift tags, bingo" width="1600" height="900"></section>')


def product_page(*, path, title, desc, og, h1, lede, media, price, buy, buy_label, has, pills=(), free=None, sections="", faq=(), cross="", active="", peek=""):
    """Standard product page: hero (copy + pinned print), what's inside, extra sections, FAQ, bundle, cross-sell."""
    free_html = (f'<div class="free"><b class="t">Free sample</b>{free[2]}<p style="margin:.6em 0 0"><a class="btn pine" href="{free[1]}" download>{free[0]}</a></p></div>') if free else ""
    body = (f'<div class="wrap"><section class="hero" style="padding-bottom:20px"><div><span class="eyebrow">Cozy Critters</span><h1>{h1}</h1><p class="lede">{lede}</p>'
            f'<div class="pills">{"".join(f"<span class=pill>{html.escape(p)}</span>" for p in pills)}</div>{free_html}'
            f'<div class="buy">{pricetag(price)}<a class="btn" href="{buy}">{buy_label}</a></div></div>'
            f'<div style="position:relative;padding:16px">{media}{peek}</div></section>'
            f'<section class="sheet"><span class="tape"></span><h2>What\'s in the pack</h2><ul class="has" style="columns:2 260px;margin-top:14px">{"".join(f"<li>{x}</li>" for x in has)}</ul>{sections}</section>'
            f'<section class="sheet"><h2>Questions</h2>{faq_html(faq)}</section>'
            f'{bundle_block()}<section class="sheet pine"><h2>Keep browsing the shelf</h2>{cross}</section></div>')
    return page(title, desc, BASE + path, og, body, faq_ld(faq), active)


def cross_links(skip):
    items = [("/", "Sticker pack", "24 die-cut critters, $4"), ("/christmas-coloring-pages/", "Coloring pages", "16 pages for kids, $3"),
             ("/christmas-gift-tags/", "Gift tags", "30 printable tags, $3"), ("/christmas-bingo-printable/", "Picture bingo", "30 cards + memory game, $4")]
    a = "".join(f'<a class="tool" href="{u}"><b>{t}</b><span>{d}</span></a>' for u, t, d in items if u != skip)
    return f'<div class="tools">{a}</div><p style="margin-top:16px">Planning a party? Try the free <a href="/bingo-card-generator/">bingo generator</a>, <a href="/secret-santa-generator/">Secret Santa draw</a> or <a href="/white-elephant-generator/">White Elephant tracker</a>.</p>'
