"""Logo da Fresh Arts redesenhado em vetor, a partir do logo do Instagram e da Fresha
(docs/logo-fresha.jpg): letras de grafite "Fresh" (amarelo para verde) e "Arts" (amarelo,
laranja e vermelho), contorno preto, extrusão azul-petróleo, poste de barbeiro no meio e as
bandeiras da Irlanda e do Brasil embaixo.

As letras saem das curvas da fonte Knewave (OFL), letra por letra, com escala e giro para
imitar o "arco" do grafite original. As transformações ficam gravadas nas coordenadas, para
o degradê em userSpaceOnUse funcionar em todas as camadas.
"""
import pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.misc.transform import Transform

HERE = pathlib.Path(__file__).resolve().parent
FONTE = TTFont(HERE / "fontes-logo" / "SedgwickAveDisplay-Regular.ttf")
GS = FONTE.getGlyphSet(); CMAP = FONTE.getBestCmap(); UPM = FONTE["head"].unitsPerEm


def r1(d):
    """Arredonda os números do path para 1 casa (o arquivo cai à metade)."""
    import re
    return re.sub(r"-?\d+\.\d+", lambda m: ("%.1f" % float(m.group())).rstrip("0").rstrip("."), d)


def letra(ch, x, base, tam, giro=0, incl=-0.06, larg=0.80):
    """Path da letra `ch` com a base em (x, base), altura `tam` px, giro em graus e inclinação."""
    nome = CMAP[ord(ch)]; g = GS[nome]
    s = tam / UPM
    t = Transform().translate(x, base).rotate(giro * 3.14159 / 180).skew(incl, 0).scale(s * larg, -s)
    pen = SVGPathPen(GS); g.draw(TransformPen(pen, t))
    return r1(pen.getCommands()), g.width * s * larg


# (letra, avanço extra, altura, giro, sobe) para imitar o arco do original
FRESH = [("F", -1, 200, -5, 0), ("r", 0, 158, -3, 8), ("e", 0, 150, -2, 12), ("s", 0, 156, -1, 10), ("H", 0, 192, 3, 2)]
ARTS = [("A", -1, 200, 3, 0), ("r", 0, 158, 3, 10), ("t", 0, 172, 3, 8), ("s", 0, 178, 6, -2)]


def palavra(lista, x0, base):
    ds = []; x = x0
    for ch, extra, tam, giro, sobe in lista:
        d, w = letra(ch, x, base - sobe, tam, giro)
        ds.append(d); x += w + extra
    return " ".join(ds), x


D_FRESH, FIM_FRESH = palavra(FRESH, 24, 248)
D_ARTS, FIM_ARTS = palavra(ARTS, FIM_FRESH + 48, 252)
LARG = int(FIM_ARTS + 26)
POSTE_X = FIM_FRESH + 24

EXTRUSAO = [(i * 1.1, i * 2.0) for i in range(1, 8)]


def camadas(d, grad, pid):
    """Camadas do grafite: base preta grossa, extrusão azul-petróleo, aro preto e a letra com degradê
    (o traço do mesmo degradê engorda a letra da fonte, que é fina perto do original)."""
    ext = "".join('<use href="#%s" transform="translate(%.1f %.1f)"/>' % (pid, dx, dy) for dx, dy in EXTRUSAO)
    return ('<path id="%s" d="%s"/>' % (pid, d),
            '<g fill="#0b0b0b" stroke="#0b0b0b" stroke-width="22" stroke-linejoin="round"><use href="#%s"/>%s</g>' % (pid, ext) +
            '<g fill="url(#fa-ext)" stroke="url(#fa-ext)" stroke-width="8" stroke-linejoin="round">%s</g>' % ext +
            '<use href="#%s" fill="#0b0b0b" stroke="#0b0b0b" stroke-width="13" stroke-linejoin="round"/>' % pid +
            '<use href="#%s" fill="url(#%s)" stroke="url(#%s)" stroke-width="7" stroke-linejoin="round"/>' % (pid, grad, grad))


def poste(cx, topo=34, fundo=252):
    """Poste de barbeiro: cúpula cromada, tubo com listras vermelhas, brancas e azuis e bola embaixo."""
    w = 44; h = fundo - topo - 84
    y0 = topo + 30
    listras = "".join(
        '<path d="M%.1f %.1f l%d %d v18 l%d %d z" fill="%s"/>' % (cx - w / 2 - 20, y0 + k * 22 - 30, w + 40, -26, -(w + 40), 26, c)
        for k, c in enumerate(["#d7262b", "#fff", "#1d3f95", "#fff"] * 3))
    return (
        '<g>'
        # sombra / contorno geral
        '<rect x="%.1f" y="%.1f" width="%d" height="%d" rx="6" fill="#0b0b0b" stroke="#0b0b0b" stroke-width="12"/>' % (cx - w / 2, y0, w, h) +
        '<clipPath id="fa-tubo"><rect x="%.1f" y="%.1f" width="%d" height="%d" rx="4"/></clipPath>' % (cx - w / 2, y0, w, h) +
        '<g clip-path="url(#fa-tubo)"><rect x="%.1f" y="%.1f" width="%d" height="%d" fill="#fff"/>%s'
        '<rect x="%.1f" y="%.1f" width="%d" height="%d" fill="url(#fa-vidro)"/></g>' % (cx - w / 2, y0, w, h, listras, cx - w / 2, y0, w, h) +
        # cúpula
        '<path d="M%.1f %.1f q0 -36 %.1f -36 q%.1f 0 %.1f 36 z" fill="url(#fa-cromo)" stroke="#0b0b0b" stroke-width="5" stroke-linejoin="round"/>'
        % (cx - w / 2 - 8, y0 + 2, w / 2 + 8, w / 2 + 8, w / 2 + 8) +
        '<rect x="%.1f" y="%.1f" width="%d" height="11" rx="4" fill="url(#fa-cromo)" stroke="#0b0b0b" stroke-width="5"/>' % (cx - w / 2 - 11, y0 - 4, w + 22) +
        '<circle cx="%.1f" cy="%.1f" r="5" fill="url(#fa-cromo)" stroke="#0b0b0b" stroke-width="4"/>' % (cx, y0 - 33) +
        # base e bola
        '<rect x="%.1f" y="%.1f" width="%d" height="12" rx="4" fill="url(#fa-cromo)" stroke="#0b0b0b" stroke-width="5"/>' % (cx - w / 2 - 11, y0 + h - 4, w + 22) +
        '<ellipse cx="%.1f" cy="%.1f" rx="%d" ry="22" fill="url(#fa-cromo)" stroke="#0b0b0b" stroke-width="5"/>' % (cx, y0 + h + 26, w / 2 + 12) +
        '<path d="M%.1f %.1f q%d 10 %d 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".8"/>' % (cx - 14, y0 + h + 18, 14, 28) +
        '</g>')


def bandeira(x, y, tipo, w=64, h=40):
    """Bandeira ondulada com contorno preto (Irlanda ou Brasil)."""
    onda = "M0 4 Q%.1f -4 %.1f 4 T%.1f 4 V%.1f Q%.1f %.1f %.1f %.1f T0 %.1f Z" % (w / 4, w / 2, w, h + 4, w * .75, h - 4, w / 2, h + 4, h + 4)
    cid = "fa-b" + tipo
    if tipo == "ie":
        miolo = ('<rect width="%.1f" height="%d" fill="#169b62"/><rect x="%.1f" width="%.1f" height="%d" fill="#fff"/>'
                 '<rect x="%.1f" width="%.1f" height="%d" fill="#ff883e"/>' % (w / 3, h + 10, w / 3, w / 3, h + 10, 2 * w / 3, w / 3 + 2, h + 10))
    else:
        cx, cy = w / 2, h / 2 + 4
        miolo = ('<rect width="%d" height="%d" fill="#229e45"/>' % (w + 2, h + 10) +
                 '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="#f8e509"/>' % (cx, cy - 15, cx + 25, cy, cx, cy + 15, cx - 25, cy) +
                 '<circle cx="%.1f" cy="%.1f" r="9.5" fill="#2b49a3"/>' % (cx, cy) +
                 '<path d="M%.1f %.1f q9 -4 19 2" fill="none" stroke="#fff" stroke-width="2"/>' % (cx - 9.5, cy - 1))
    return ('<g transform="translate(%.1f %.1f)"><clipPath id="%s"><path d="%s"/></clipPath>'
            '<path d="%s" fill="#0b0b0b" stroke="#0b0b0b" stroke-width="9" stroke-linejoin="round" transform="translate(2 3)"/>'
            '<g clip-path="url(#%s)">%s</g><path d="%s" fill="none" stroke="#0b0b0b" stroke-width="3"/></g>'
            % (x, y, cid, onda, onda, cid, miolo, onda))


DEFS = (
    '<defs>'
    '<linearGradient id="fa-fresh" gradientUnits="userSpaceOnUse" x1="0" y1="90" x2="0" y2="255">'
    '<stop offset="0" stop-color="#fff200"/><stop offset=".45" stop-color="#d5e51d"/><stop offset="1" stop-color="#4fae3a"/></linearGradient>'
    '<linearGradient id="fa-arts" gradientUnits="userSpaceOnUse" x1="0" y1="90" x2="0" y2="258">'
    '<stop offset="0" stop-color="#ffe600"/><stop offset=".45" stop-color="#ff9b12"/><stop offset="1" stop-color="#e5242a"/></linearGradient>'
    '<linearGradient id="fa-ext" gradientUnits="userSpaceOnUse" x1="0" y1="150" x2="0" y2="265">'
    '<stop offset="0" stop-color="#2fb6c4"/><stop offset="1" stop-color="#0b5e6e"/></linearGradient>'
    '<linearGradient id="fa-cromo" x1="0" y1="0" x2="1" y2="0">'
    '<stop offset="0" stop-color="#8d9096"/><stop offset=".35" stop-color="#f4f5f7"/><stop offset=".6" stop-color="#c3c6cc"/><stop offset="1" stop-color="#6e7178"/></linearGradient>'
    '<linearGradient id="fa-vidro" x1="0" y1="0" x2="1" y2="0">'
    '<stop offset="0" stop-color="#000" stop-opacity=".35"/><stop offset=".35" stop-color="#fff" stop-opacity=".25"/>'
    '<stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".4"/></linearGradient>'
    '</defs>')

ALT = 360
_F = camadas(D_FRESH, "fa-fresh", "fa-pf"); _A = camadas(D_ARTS, "fa-arts", "fa-pa")
LOGO_CORPO = (DEFS.replace("</defs>", _F[0] + _A[0] + "</defs>") + bandeira(54, 258, "ie", 84, 50) + bandeira(LARG - 150, 262, "br", 84, 50) +
              _F[1] + _A[1] + '<g transform="rotate(11 %.1f 185)">%s</g>' % (POSTE_X, poste(POSTE_X, 30, 340)))
LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d">%s</svg>' % (LARG, ALT, LOGO_CORPO)

# favicon: o poste sozinho, num quadrado preto
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%.1f 0 120 300"><rect x="%.1f" y="0" width="120" height="300" rx="24" fill="#0b0b0b"/>%s%s</svg>'
           % (POSTE_X - 60, POSTE_X - 60, DEFS, poste(POSTE_X, 40, 262))).replace('viewBox="%.1f 0 120 300"' % (POSTE_X - 60), 'viewBox="%.1f 0 120 300"' % (POSTE_X - 60))

if __name__ == "__main__":
    (HERE / "logo-teste.svg").write_text(LOGO, encoding="utf-8")
    print(LARG, ALT, len(LOGO) // 1024, "KB")
