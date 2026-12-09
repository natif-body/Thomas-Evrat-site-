"""Illustration du Mag (style du site) : fond sombre, grille, halo rouge, art SVG + titre.
Usage (depuis la racine du dépôt) :
  python3 _src/illus/render.py <nom-fichier-sans-ext> <art.svgpart> "<Titre ligne>" "<mot en rouge>"
Produit img/<nom>.jpg et img/<nom>.webp (1200x1200).
Essaie Playwright/Chromium ; à défaut, rendu Pillow (fond + titre) en secours.
"""
import sys, os, asyncio
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]; FONTS = Path(__file__).resolve().parents[1] / "fonts"
name, art_path, title, accent = sys.argv[1], sys.argv[2], sys.argv[3], (sys.argv[4] if len(sys.argv) > 4 else "")
art = Path(art_path).read_text(encoding="utf-8") if art_path and Path(art_path).exists() else ""
W = H = 1200
DEFS = """<defs>
<radialGradient id="glow" cx="70%" cy="30%" r="70%"><stop offset="0" stop-color="#D8362B" stop-opacity=".55"/><stop offset="1" stop-color="#0A0A0A" stop-opacity="0"/></radialGradient>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FF6A4D"/><stop offset=".5" stop-color="#E5483D"/><stop offset="1" stop-color="#B8261D"/></linearGradient>
<filter id="n"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .06 0"/></filter>
<pattern id="grid" width="60" height="60" patternUnits="userSpaceOnUse"><path d="M60 0H0V60" fill="none" stroke="#fff" stroke-opacity=".05"/></pattern>
<filter id="blur"><feGaussianBlur stdDeviation="30"/></filter></defs>
<rect width="100%" height="100%" fill="#0E0D0C"/><rect width="100%" height="100%" fill="url(#grid)"/><rect width="100%" height="100%" fill="url(#glow)"/>"""
def esc(t): return t.replace("&", "&amp;").replace("<", "&lt;")
TITLE = f'<text x="80" y="1110" font-family="U" font-size="64" fill="#F4F0EA" letter-spacing="-2">{esc(title)} <tspan fill="url(#g)">{esc(accent)}</tspan></text>'
svg = f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>{DEFS}{art}{TITLE}<rect width='100%' height='100%' filter='url(#n)'/></svg>"
out_png = ROOT / "img" / f"{name}.png"
async def pw():
    from playwright.async_api import async_playwright
    css = f"@font-face{{font-family:U;src:url('file://{FONTS}/Unbounded-700.ttf')}}@font-face{{font-family:M;src:url('file://{FONTS}/Manrope-600.ttf')}}body{{margin:0}}"
    tmp = ROOT / "_src" / "illus" / f"_{name}.html"; tmp.write_text(f"<html><head><style>{css}</style></head><body>{svg}</body></html>", encoding="utf-8")
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": W, "height": H})
        await pg.goto("file://" + str(tmp)); await pg.wait_for_timeout(400); await pg.screenshot(path=str(out_png)); await b.close()
    tmp.unlink()
def pil():
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    im = Image.new("RGB", (W, H), (14, 13, 12)); d = ImageDraw.Draw(im)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(26, 25, 24))
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(26, 25, 24))
    glow = Image.new("L", (W, H), 0); ImageDraw.Draw(glow).ellipse([380, -200, 1300, 700], fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(160)); im = Image.composite(Image.new("RGB", (W, H), (216, 54, 43)), im, glow)
    d = ImageDraw.Draw(im); f = ImageFont.truetype(str(FONTS / "Unbounded-700.ttf"), 64)
    d.text((80, 1040), title + " ", font=f, fill=(244, 240, 234)); w = d.textlength(title + " ", font=f)
    d.text((80 + w, 1040), accent, font=f, fill=(229, 72, 61)); im.save(out_png)
try:
    asyncio.run(pw())
except Exception as e:
    print("Playwright indisponible, rendu Pillow :", e); pil()
from PIL import Image
im = Image.open(out_png).convert("RGB")
im.save(ROOT / "img" / f"{name}.jpg", quality=88, optimize=True, progressive=True); im.save(ROOT / "img" / f"{name}.webp", quality=84); out_png.unlink()
print("OK img/%s.jpg" % name)
