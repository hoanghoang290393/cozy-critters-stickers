"""sitemap.xml from every docs/**/index.html that exists."""
import glob, os
BASE = "https://hoanghoang290393.github.io/cozy-critters-stickers/"
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
urls = [BASE] + sorted(BASE + os.path.relpath(os.path.dirname(f), D) + "/" for f in glob.glob(os.path.join(D, "*", "index.html")))
open(os.path.join(D, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc></url>" for u in urls) + "</urlset>\n")
print("\n".join(urls))
