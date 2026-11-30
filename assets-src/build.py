"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import html, json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
sys.path.insert(0, str(HERE))
import logo as L
SITE = "https://freshartsbarbershop.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo redesenhado em vetor (assets-src/logo.py), igual ao logo do Instagram e da Fresha.
LOGO = L.LOGO
MARCA = LOGO.replace('<svg xmlns="http://www.w3.org/2000/svg" ', '<svg role="img" aria-label="Fresh Arts Barbershop" ', 1)

# Tabela de serviços da Fresha (30/11/2026). Nomes em inglês e o português que eles mesmos escrevem.
SERVICOS = [
    {"id": "fadebeard", "en": "Zero / skin fade + beard trim", "pt": "Degradê ou social + barba", "min": 75, "eur": 35},
    {"id": "fade", "en": "Zero / skin fade, basic haircut", "pt": "Corte degradê ou social", "min": 45, "eur": 25},
    {"id": "long", "en": "Long hair, scissors", "pt": "Corte na tesoura", "min": 45, "eur": 30},
    {"id": "beardtrim", "en": "Beard trim, line up", "pt": "Barba alinhada", "min": 30, "eur": 15},
    {"id": "shave", "en": "Beard shave", "pt": "Barba lisa", "min": 30, "eur": 10},
    {"id": "trim", "en": "Trim, neckline only", "pt": "Só o pezinho", "min": 20, "eur": 15},
    {"id": "side", "en": "Side cut female, neck shave", "pt": "Corte lateral ou nuca feminino", "min": 20, "eur": 20},
    {"id": "brow", "en": "Eyebrow", "pt": "Sobrancelha", "min": 10, "eur": 10},
    {"id": "kids", "en": "Kids cut, boys", "pt": "Corte infantil menino", "min": 45, "eur": 20, "kid": True},
]


def dur(m, pt=False):
    h, r = divmod(m, 60)
    return (("%d h" % h) if h else "") + (" " if h and r else "") + (("%d min" % r) if r else "")


def precos_html():
    out = []
    for k, s in enumerate(SERVICOS):
        e = html.escape
        out.append(
            '<li class="preco rv" style="--i:%d"><button type="button" class="preco-bt" data-add="%s" aria-label="%s">'
            '<span class="preco-nome"><b>%s</b><i lang="pt-BR">%s</i></span>'
            '<span class="preco-tempo">%s</span><span class="preco-eur">€%d</span>'
            '<span class="preco-mais" aria-hidden="true">+</span></button></li>'
            % (k, s["id"], e("Add %s to the crew booking" % s["en"]), e(s["en"]), e(s["pt"]), dur(s["min"]), s["eur"]))
    return "\n".join(out)


I = {
    "MARCA": MARCA,
    "PRECOS": precos_html(),
    "SERV_JSON": json.dumps(SERVICOS, ensure_ascii=False),
    "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
    "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
    "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
    "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
    "CAL": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
    "SETA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>',
    "COPIA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V5a1 1 0 0 0-1-1H5a1 1 0 0 0-1 1v10a1 1 0 0 0 1 1h3"/></svg>',
    "ESTRELA": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3 6.1 20.6l1.3-6.6L2.5 9.4l6.6-.8z"/></svg>',
    "TESOURA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="6" cy="7" r="3"/><circle cx="6" cy="17" r="3"/><path d="M8.5 8.5L20 18M8.5 15.5L20 6"/></svg>',
    # escorrido de tinta (spray), usado na borda das seções
    "PINGOS": ('<svg class="pingos" viewBox="0 0 1200 60" preserveAspectRatio="none" aria-hidden="true">'
               '<path d="M0 0h1200v14c-14 0-16 8-18 20s-4 16-8 16-6-6-6-18-4-14-12-14H880c-10 0-12 6-13 22s-3 26-8 26-7-10-8-26-3-22-12-22H560'
               'c-8 0-10 4-11 12s-3 10-6 10-5-4-6-10-3-12-10-12H300c-9 0-11 8-12 18s-3 14-7 14-6-6-6-14-3-18-12-18H0z" fill="currentColor"/></svg>'),
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(L.FAVICON, encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(LOGO, encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
