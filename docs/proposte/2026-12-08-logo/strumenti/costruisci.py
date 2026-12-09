# Costruisce i loghi in vettoriale, con lettere trasformate in tracciati.
# Unità di misura: U = altezza delle maiuscole di «DESIDERI» nella versione grande = 100.
import math, json, os, glob, io
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

QUI = os.path.dirname(os.path.abspath(__file__))
def trova(nome):
    return glob.glob(os.path.join(QUI, 'pkg', '*', 'package', 'files', nome))[0]

INK, MATTONE, CARTA = '#1E2724', '#8E2B11', '#F3EEE4'
U = 100.0
T = 0.055 * U            # spessore dei filetti
SOTTO = 'GEOMETRI & IMMOBILIARE · DAL 1985'

class Font:
    def __init__(self, path):
        tt = TTFont(path); tt.flavor = None
        buf = io.BytesIO(); tt.save(buf); raw = buf.getvalue()
        self.tt = TTFont(io.BytesIO(raw)); self.gs = self.tt.getGlyphSet()
        self.upm = self.tt['head'].unitsPerEm
        self.cap = self.tt['OS/2'].sCapHeight
        self.hbfont = hb.Font(hb.Face(raw))
        self.order = self.tt.getGlyphOrder()

CORM = Font(trova('cormorant-garamond-latin-600-normal.woff2'))
MONT = Font(trova('montserrat-latin-500-normal.woff2'))

FEAT = {'kern': True, 'liga': False}   # funzioni OpenType usate per comporre

def testo(font, s, cap, track=0.0):
    """Tracciato del testo: linea di base a y=0, primo segno d'inchiostro a x=0.
    track = spaziatura aggiunta tra le lettere, in frazioni del corpo (em)."""
    k = cap / font.cap
    buf = hb.Buffer(); buf.add_str(s); buf.guess_segment_properties()
    hb.shape(font.hbfont, buf, FEAT)
    x = 0.0; pezzi = []; minx = maxx = None
    n = len(buf.glyph_infos)
    for i, (inf, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
        g = font.order[inf.codepoint]
        bp = BoundsPen(font.gs); font.gs[g].draw(bp)
        if bp.bounds:
            a = x + bp.bounds[0] * k; b = x + bp.bounds[2] * k
            minx = a if minx is None else min(minx, a); maxx = b if maxx is None else max(maxx, b)
        pezzi.append((g, x))
        x += pos.x_advance * k
        if i < n - 1: x += track * font.upm * k
    pen = SVGPathPen(font.gs, ntos=lambda v: ('%.1f' % v).rstrip('0').rstrip('.'))
    for g, gx in pezzi:
        font.gs[g].draw(TransformPen(pen, (k, 0, 0, -k, gx - minx, 0)))
    return pen.getCommands(), maxx - minx

def giustifica(font, s, cap, larghezza):
    lo, hi = -0.05, 2.0
    for _ in range(50):
        m = (lo + hi) / 2
        if testo(font, s, cap, m)[1] > larghezza: hi = m
        else: lo = m
    d, w = testo(font, s, cap, lo)
    return d, w, lo

class Disegno:
    def __init__(self, ox=0.0, oy=0.0):
        self.el = []; self.guide = []; self.ox = ox; self.oy = oy
    def P(self, x, y): return x + self.ox, y + self.oy
    def path(self, d, x, y, fill=INK):
        x, y = self.P(x, y)
        self.el.append(f'<path transform="translate({x:.2f} {y:.2f})" d="{d}" fill="{fill}"/>')
    def linea(self, pts, col=INK, w=T, join='miter'):
        p = ' '.join('%.2f,%.2f' % self.P(a, b) for a, b in pts)
        self.el.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linecap="butt" stroke-linejoin="{join}" stroke-miterlimit="12"/>')
    def pieno(self, x, y, w, h, fill=MATTONE):
        x, y = self.P(x, y)
        self.el.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fill}"/>')
    def cornice(self, x, y, w, h, col=INK, sw=T):
        x, y = self.P(x, y)
        self.el.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="none" stroke="{col}" stroke-width="{sw:.2f}"/>')
    def angolo(self, x, y, sx, sy, L, col=INK, w=T):
        h = w / 2   # spigolo esterno esattamente in (x, y)
        self.linea([(x + sx * h, y + sy * L), (x + sx * h, y + sy * h), (x + sx * L, y + sy * h)], col, w)
    def g_oriz(self, y, x0, x1, nota=None):
        (a, b), (c, _) = self.P(x0, y), self.P(x1, y)
        self.guide.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{b:.1f}" stroke="#2F7DBF" stroke-width="1.6" stroke-dasharray="6 5" opacity=".9"/>')
        if nota: self.guide.append(f'<text x="{c+6:.1f}" y="{b+5:.1f}" font-family="system-ui,-apple-system,sans-serif" font-weight="600" font-size="20" fill="#2F7DBF">{nota}</text>')
    def g_vert(self, x, y0, y1, nota=None):
        (a, b), (_, d) = self.P(x, y0), self.P(x, y1)
        self.guide.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{a:.1f}" y2="{d:.1f}" stroke="#2F7DBF" stroke-width="1.6" stroke-dasharray="6 5" opacity=".9"/>')
        if nota: self.guide.append(f'<text x="{a+5:.1f}" y="{b-7:.1f}" font-family="system-ui,-apple-system,sans-serif" font-weight="600" font-size="20" fill="#2F7DBF">{nota}</text>')
    def g_testo(self, x, y, t, anchor='start'):
        a, b = self.P(x, y)
        self.guide.append(f'<text x="{a:.1f}" y="{b:.1f}" font-family="system-ui,-apple-system,sans-serif" font-weight="600" font-size="20" fill="#2F7DBF" text-anchor="{anchor}">{t}</text>')
    def g_linea(self, pts):
        p = ' '.join('%.1f,%.1f' % self.P(a, b) for a, b in pts)
        self.guide.append(f'<polyline points="{p}" stroke="#2F7DBF" stroke-width="1.6" stroke-dasharray="6 5" opacity=".9" fill="none"/>')
    def g_rett(self, x, y, w, h):
        x, y = self.P(x, y)
        self.guide.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" stroke="#2F7DBF" stroke-width="1.6" stroke-dasharray="6 5" opacity=".9" fill="none"/>')

def svg(dis, box, guide=False, margine=0.6 * U, colori=None):
    x0, y0, x1, y1 = box
    x0 -= margine; y0 -= margine; x1 += margine; y1 += margine
    if guide:
        x1 += 2.8 * U; y0 -= 0.3 * U
    corpo = '\n'.join(dis.el)
    if colori:
        for a, b in colori.items(): corpo = corpo.replace(f'"{a}"', f'"{b}"')
    g = ''
    if guide:
        g = '\n'.join(dis.guide)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.1f} {y0:.1f} {x1-x0:.1f} {y1-y0:.1f}" '
            f'role="img" aria-label="Studio Desideri">{corpo}{g}</svg>')

def riga_sotto(d, x, y, larghezza, cap=0.2 * U):
    dT, wT, tr = giustifica(MONT, SOTTO, cap, larghezza)
    d.path(dT, x, y)
    return tr

BH = 0.42 * U + 0.36 * U + U + 0.44 * U + 0.2 * U   # altezza del blocco centrato

def blocco_centrato(d, top, cx, cS=0.42 * U, cD=U, cT=0.2 * U, g1=0.36 * U, g2=0.44 * U, trS=0.42):
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, trS)
    yS = top + cS; yD = yS + g1 + cD; yT = yD + g2 + cT
    d.path(dS, cx - wS / 2, yS); d.path(dD, cx - wD / 2, yD)
    riga_sotto(d, cx - wD / 2, yT, wD, cT)
    return wD, yS, yD, yT

WD = testo(CORM, 'DESIDERI', U, 0.10)[1]

# ====================================================================== FAMIGLIA A: GLI ANGOLI (dalla 7)

def a1():
    d = Disegno()
    m = 0.75 * U
    W = WD + 2 * m; H = W / math.sqrt(2)
    top = (H - BH) / 2
    _, yS, yD, yT = blocco_centrato(d, top, W / 2)
    L = 0.55 * U
    for x, y, sx, sy in ((0, 0, 1, 1), (W, 0, -1, 1), (0, H, 1, -1), (W, H, -1, -1)):
        d.angolo(x, y, sx, sy, L)
    q = 0.26 * U; o = 0.2 * U
    d.pieno(W - o - q, o, q, q)
    d.g_rett(0, 0, W, H); d.g_testo(W / 2, -16, 'larghezza : altezza = √2, come un foglio A4', 'middle')
    d.g_oriz(H / 2, -15, W + 15, 'asse'); d.g_vert(W / 2, -5, H + 10)
    d.g_vert(m, 0, H); d.g_vert(W - m, 0, H)
    d.g_oriz(yD - U, m - 10, W - m + 10); d.g_oriz(yD, m - 10, W - m + 10)
    d.g_testo(m - 14, yD - U / 2 + 6, 'U', 'end')
    return d, (0, 0, W, H)

def a2():
    d = Disegno()
    cS, cD, cT = 0.42 * U, U, 0.17 * U
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    p = 0.42 * U
    col = 1.0 * U
    W = p + wD + p + col
    h1 = p + cS + 0.34 * U + cD + p
    h2 = 0.62 * U
    H = h1 + h2
    d.cornice(T / 2, T / 2, W - T, H - T)
    d.linea([(0, h1), (W, h1)])
    d.linea([(W - col, 0), (W - col, h1)])
    d.path(dS, p, p + cS); d.path(dD, p, p + cS + 0.34 * U + cD)
    q = 0.34 * U
    d.pieno(W - col / 2 - q / 2, h1 / 2 - q / 2, q, q)
    celle = ['GEOMETRI', 'IMMOBILIARE', 'DAL 1985']
    larg = [testo(MONT, c, cT, 0.16)[1] for c in celle]
    spazio = (W - sum(larg)) / 3
    x = 0
    for i, c in enumerate(celle):
        dc, wc = testo(MONT, c, cT, 0.16)
        cw = wc + spazio
        d.path(dc, x + (cw - wc) / 2, h1 + h2 / 2 + cT / 2)
        if i < 2: d.linea([(x + cw, h1), (x + cw, H)])
        x += cw
    d.g_vert(p, -10, H + 10, 'margine 0,42 U'); d.g_vert(W - col, -10, h1)
    d.g_testo(W + 10, h1 / 2 + 6, '← casella del timbro (1 U)')
    d.g_testo(W + 10, h1 + h2 / 2 + 6, '← campi, come in un cartiglio')
    return d, (0, 0, W, H)

def a3():
    d = Disegno()
    c = 0.62 * U
    dN, wN = testo(CORM, 'STUDIO DESIDERI', c, 0.14)
    cT = 0.2 * U
    pad = 0.62 * U
    W = wN + 2 * pad
    yN = pad + c
    yT = yN + 0.34 * U + cT
    H = yT + pad
    d.path(dN, pad, yN)
    riga_sotto(d, pad, yT, wN, cT)
    L = 0.42 * U
    for x, y, sx, sy in ((0, 0, 1, 1), (W, 0, -1, 1), (0, H, 1, -1), (W, H, -1, -1)):
        d.angolo(x, y, sx, sy, L)
    q = 0.2 * U
    d.pieno(W - 0.16 * U - q, 0.16 * U, q, q)
    d.g_rett(0, 0, W, H)
    d.g_vert(pad, -10, H + 10, 'margine = altezza delle lettere')
    d.g_oriz(yN - c, -10, W + 10); d.g_oriz(yN, -10, W + 10)
    return d, (0, 0, W, H)

def a4():
    d = Disegno()
    m = 0.9 * U
    W = WD + 2 * m
    H = BH + 2 * 0.75 * U
    blocco_centrato(d, 0.75 * U, W / 2)
    L = 0.55 * U
    for x, y, sx, sy in ((0, 0, 1, 1), (0, H, 1, -1), (W, H, -1, -1)):
        d.angolo(x, y, sx, sy, L)
    q = 0.3 * U
    d.pieno(W - q, 0, q, q)
    d.g_rett(0, 0, W, H)
    d.g_testo(W + 10, q / 2 + 6, '← il timbro chiude la cornice')
    return d, (0, 0, W, H)

def a5():
    d = Disegno()
    m = 0.55 * U
    W = WD + 2 * m
    H = BH + 2 * 0.6 * U
    blocco_centrato(d, 0.6 * U, W / 2)
    L = 1.1 * U
    d.angolo(0, 0, 1, 1, L)
    d.angolo(W, H, -1, -1, L)
    q = 0.26 * U
    d.pieno(W - q, 0, q, q)
    d.g_rett(0, 0, W, H)
    d.g_linea([(0, 0), (W, H)])
    d.g_testo(W + 10, H / 2, '← angoli opposti sulla diagonale')
    return d, (0, 0, W, H)

# ====================================================================== FAMIGLIA B: IL TETTO (dalla 3)

def b1(d=None):
    d = d or Disegno()
    cS, cD, cT = 0.5 * U, U, 0.2 * U
    gap = 0.42 * U
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.30)
    yS = cS
    yD = cS + gap + cD
    d.path(dS, 0, yS); d.path(dD, 0, yD)
    ye = cS + gap / 2
    xl = wS + 0.42 * U; xr = wD
    xc = (xl + xr) / 2
    ang = math.degrees(math.atan(ye / ((xr - xl) / 2)))
    d.linea([(xl, ye), (xc, 0), (xr, ye)], MATTONE)
    yg = yD + 0.3 * U
    d.linea([(0, yg), (wD, yg)], MATTONE)
    yT = yg + 0.36 * U + cT
    riga_sotto(d, 0, yT, wD, cT)
    d.g_oriz(0, -15, wD + 15, 'colmo = cima di STUDIO')
    d.g_oriz(ye, -15, wD + 15, 'gronde a metà dello spazio')
    d.g_oriz(yD - cD, -15, wD + 15); d.g_oriz(yD, -15, wD + 15)
    d.g_oriz(yg, -15, wD + 15, 'linea di terra')
    d.g_vert(0, -20, yT + 15); d.g_vert(wD, -20, yT + 15)
    d.g_vert(xc, -20, ye); d.g_vert(xl, ye, yS + 25)
    d.g_testo(xl + 10, ye + 26, f'falde a {ang:.0f}°')
    d.g_testo(-12, yD - cD / 2 + 6, 'U', 'end')
    return d, (0, 0, wD, yT)

def b2():
    d = Disegno()
    cS, cD, cT = 0.4 * U, U, 0.2 * U
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.30)
    b, clr = 0.14 * U, 0.17 * U
    x0 = (wD - wS) / 2
    ang = math.ceil(math.degrees(math.atan((b + cS + clr) / x0)) * 2) / 2
    ye = wD / 2 * math.tan(math.radians(ang))
    d.linea([(0, ye), (wD / 2, 0), (wD, ye)], MATTONE)
    yS = ye - b
    d.path(dS, x0, yS)
    yD = ye + 0.36 * U + cD
    d.path(dD, 0, yD)
    yg = yD + 0.3 * U
    d.linea([(0, yg), (wD, yg)], MATTONE)
    yT = yg + 0.36 * U + cT
    riga_sotto(d, 0, yT, wD, cT)
    d.g_vert(wD / 2, -20, yT + 15, 'asse'); d.g_vert(0, -20, yT + 15); d.g_vert(wD, -20, yT + 15)
    d.g_oriz(0, -15, wD + 15, 'colmo'); d.g_oriz(ye, -15, wD + 15, 'gronde')
    d.g_oriz(yg, -15, wD + 15, 'linea di terra')
    d.g_testo(wD + 20, ye / 2 + 30, f'falde a {ang:g}°: la minima', 'start'); d.g_testo(wD + 20, ye / 2 + 56, 'perché STUDIO stia dentro')
    return d, (0, 0, wD, yT)

def b3():
    d = Disegno()
    c = 0.62 * U; cT = 0.2 * U
    dN, wN = testo(CORM, 'STUDIO DESIDERI', c, 0.14)
    sp = 0.3 * U
    ang = 12.0
    ye = (wN / 2 + sp) * math.tan(math.radians(ang))
    d.linea([(-sp, ye), (wN / 2, 0), (wN + sp, ye)], MATTONE)
    yN = ye + 0.3 * U + c
    d.path(dN, 0, yN)
    yT = yN + 0.34 * U + cT
    riga_sotto(d, 0, yT, wN, cT)
    d.g_vert(wN / 2, -20, yT + 15, 'asse'); d.g_vert(0, -20, yT + 15); d.g_vert(wN, -20, yT + 15)
    d.g_testo(-sp, ye + 30, '← sporto di gronda 0,3 U')
    d.g_testo(wN * 0.62, ye / 2 - 4, f'falde a {ang:.0f}°')
    return d, (-sp, 0, wN + sp, yT)

def b4():
    d = Disegno()
    m = 0.5 * U
    W = WD + 2 * m
    ang = 22.5
    ye = W / 2 * math.tan(math.radians(ang))
    sp = 0.55 * U
    d.linea([(T / 2, ye + sp), (T / 2, ye), (W / 2, 0), (W - T / 2, ye), (W - T / 2, ye + sp)], MATTONE)
    top = ye - 0.1 * U
    _, yS, yD, yT = blocco_centrato(d, top, W / 2, g2=0.5 * U)
    yg = yD + 0.26 * U
    d.linea([(0, yg), (W, yg)], MATTONE)
    d.g_vert(W / 2, -20, yT + 15, 'asse')
    d.g_testo(W + 20, ye / 2, 'falde a 22,5°'); d.g_testo(W + 20, ye / 2 + 26, '(mezzo angolo retto)')
    d.g_oriz(ye + sp, -15, W + 15, 'muri accennati 0,55 U')
    return d, (0, 0, W, yT)

def b5():
    m = 0.7 * U
    _, box = b1(Disegno())
    w = box[2] - box[0]; h = box[3] - box[1]
    W = w + 2 * m; H = W / math.sqrt(2)
    oy = (H - h) / 2
    d = Disegno(m, oy)
    b1(d)
    d.guide = []; d.ox = d.oy = 0
    L = 0.5 * U
    for x, y, sx, sy in ((0, 0, 1, 1), (W, 0, -1, 1), (0, H, 1, -1), (W, H, -1, -1)):
        d.angolo(x, y, sx, sy, L)
    d.g_rett(0, 0, W, H); d.g_testo(W / 2, -16, 'cornice 1 : √2, come A1', 'middle')
    d.g_vert(m, 0, H); d.g_vert(W - m, 0, H)
    return d, (0, 0, W, H)

# ====================================================================== ICONE

def ic_angoli():
    d = Disegno(); S = 2.2 * U
    c = 0.88 * U
    dS, wS = testo(CORM, 'SD', c, 0.02)
    d.path(dS, (S - wS) / 2, S / 2 + c / 2)
    L = 0.45 * U; w = T * 1.4
    for x, y, sx, sy in ((0, 0, 1, 1), (0, S, 1, -1), (S, S, -1, -1)):
        d.angolo(x, y, sx, sy, L, w=w)
    q = 0.34 * U
    d.pieno(S - q, 0, q, q)
    return d, (0, 0, S, S)

def ic_tetto():
    d = Disegno(); S = 2.2 * U
    c = 1.05 * U
    dD, wD = testo(CORM, 'D', c, 0)
    half = 0.78 * U; w = T * 1.4
    ytop = 0.3 * U
    ye = ytop + half * math.tan(math.radians(22.5))
    d.linea([(S / 2 - half, ye), (S / 2, ytop), (S / 2 + half, ye)], MATTONE, w)
    yb = ye + 0.24 * U + c
    d.path(dD, (S - wD) / 2, yb)
    yg = yb + 0.2 * U
    d.linea([(S / 2 - half, yg), (S / 2 + half, yg)], MATTONE, w)
    return d, (0, 0, S, S)

LOGHI = [
    ('a1', a1, 'Angoli · foglio A', 'Cornice in proporzione 1 : √2, la stessa dei fogli A4 e A3 su cui lavora un geometra. Il quadratino mattone è il timbro.'),
    ('a2', a2, 'Il cartiglio', 'La tabella che sta in basso a destra di ogni tavola tecnica: nome, campi e casella del timbro.'),
    ('a3', a3, 'Angoli in riga', 'Tutto su una riga: per insegna, testata del sito, firma email e biglietto orizzontale.'),
    ('a4', a4, 'Il quarto angolo', 'Tre angoli a L; il quarto è pieno, in mattone: il timbro chiude la cornice.'),
    ('a5', a5, 'La squadra', 'Solo due angoli opposti, più lunghi: più aria, meno cornice.'),
    ('b1', b1, 'Tetto sul nome', 'La 3 rifatta con le misure: il tetto parte dopo STUDIO e scende esatto sul bordo di DESIDERI. La linea di terra chiude.'),
    ('b2', b2, 'Il frontone', 'Tetto simmetrico sopra DESIDERI, con STUDIO dentro il triangolo, come nel frontone di una casa.'),
    ('b3', b3, 'Tetto lungo', 'Nome su una riga sotto un tetto basso, con la gronda che sporge come nelle case toscane.'),
    ('b4', b4, 'Casa aperta', 'Tetto e due muri accennati: il nome sta dentro la casa.'),
    ('b5', b5, 'Tetto nel foglio', 'La 3 dentro gli angoli della 7: casa e disegno tecnico insieme.'),
    ('ic-angoli', ic_angoli, 'Icona «angoli»', 'Per favicon, profilo social, timbro.'),
    ('ic-tetto', ic_tetto, 'Icona «tetto»', 'Per favicon, profilo social, timbro.'),
]

def esporta(LOGHI, cartella, uguale_negativo=()):
  out = os.path.join(QUI, cartella); os.makedirs(out, exist_ok=True)
  dati = {}
  for nome, fn, titolo, perche in LOGHI:
      dis, box = fn()
      mg = 0.22 * U if nome.startswith('ic') else 0.5 * U
      v = {
          'colore': svg(dis, box, margine=mg),
          'costruzione': svg(dis, box, guide=True, margine=0.9 * U),
          'uncolore': svg(dis, box, margine=mg, colori={MATTONE: INK}),
          'negativo': svg(dis, box, margine=mg) if nome in uguale_negativo else svg(dis, box, margine=mg, colori={MATTONE: '#D9774F', INK: CARTA}),
      }
      for k, s in v.items():
          open(f'{out}/{nome}-{k}.svg', 'w').write(s)
      dati[nome] = {'titolo': titolo, 'perche': perche, **v}
  json.dump(dati, open(f'{out}/dati.json', 'w'))
  print('ok', len(dati))

  return dati

if __name__ == '__main__':
    esporta(LOGHI, 'out')
