"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, frase do que é, foto real do Instagram e dois selos verdadeiros (Google 5,0 e área kids).
JPEG abaixo de 300 KB."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
import logo as L
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Lexend+Deca:wght@500;700&display=swap" rel="stylesheet">
<style>*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#0b0b0b;color:#f7f5ef;font-family:"Lexend Deca",sans-serif;position:relative}}
.nevoa{{position:absolute;inset:0;background:radial-gradient(40% 50% at 15% 30%,rgba(198,226,31,.25),transparent 70%),radial-gradient(35% 45% at 55% 20%,rgba(255,155,18,.22),transparent 70%),radial-gradient(40% 40% at 40% 95%,rgba(47,182,196,.2),transparent 70%)}}
.poste{{position:absolute;left:0;right:0;bottom:0;height:16px;background:repeating-linear-gradient(-45deg,#e5242a 0 14px,#f7f5ef 14px 28px,#1d3f95 28px 42px,#f7f5ef 42px 56px)}}
.esq{{position:absolute;left:56px;top:40px;width:690px}}
.esq svg{{width:640px;height:auto;display:block;margin-left:-10px}}
h1{{font-family:"Bebas Neue";font-weight:400;font-size:64px;line-height:1;margin-top:8px;text-shadow:3px 4px 0 #0b5e6e}}
h1 span{{color:#ffb21a}}
.selos{{display:flex;gap:14px;margin-top:20px}}
.selos span{{border:3px solid #f7f5ef;border-radius:999px;padding:8px 18px;font-weight:700;font-size:23px}}
.selos span.y{{background:#fff200;border-color:#fff200;color:#0b0b0b}}
.foto{{position:absolute;right:56px;top:52px;width:356px;background:#f7f5ef;padding:8px;border-radius:16px;transform:rotate(3deg);box-shadow:0 0 0 4px #0b0b0b,12px 14px 0 4px #0b5e6e,12px 14px 0 7px #0b0b0b}}
.foto img{{width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:10px;display:block}}
.fita{{position:absolute;top:-16px;left:50%;width:110px;height:30px;margin-left:-55px;background:rgba(255,242,0,.85);transform:rotate(-4deg)}}
</style></head><body><div class="nevoa"></div>
<div class="esq">{L.LOGO}
<h1>Brazilian barbershop<br><span>Phibsborough, Dublin 7</span></h1>
<div class="selos"><span class="y">&#9733; 5.0 on Google</span><span>Kids area</span><span>Fades &amp; beards</span></div></div>
<div class="foto"><span class="fita"></span><img src="{IMG}/fade-beard.jpg"></div>
<div class="poste"></div></body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
