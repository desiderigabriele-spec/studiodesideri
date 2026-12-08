# Quarto giro: altre dieci varianti dalla 7 (angoli) e dalla 3 (tetto). Usa gli strumenti di costruisci.py.
from costruisci import *

def angoli4(d, W, H, L, salta=(), w=T, col=INK):
    for i, (x, y, sx, sy) in enumerate(((0, 0, 1, 1), (W, 0, -1, 1), (0, H, 1, -1), (W, H, -1, -1))):
        if i not in salta: d.angolo(x, y, sx, sy, L, col, w)

# ====================================================================== ANGOLI

def e1():
    """A sinistra: impaginato come una tavola, testo allineato a sinistra."""
    d = Disegno()
    cS, cD, cT = 0.42 * U, U, 0.2 * U
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    d1, w1 = testo(MONT, 'GEOMETRI & IMMOBILIARE', cT, 0.28)
    d2, w2 = testo(MONT, 'DAL 1985', cT, 0.3)
    pad = 0.7 * U
    W = pad + wD + pad
    yS = pad + cS; yD = yS + 0.34 * U + cD; y1 = yD + 0.44 * U + cT; y2 = y1 + 0.26 * U + cT
    H = y2 + pad
    d.path(dS, pad, yS); d.path(dD, pad, yD); d.path(d1, pad, y1); d.path(d2, pad, y2, MATTONE)
    angoli4(d, W, H, 0.5 * U, salta=(1,))
    q = 0.3 * U
    d.pieno(W - q, 0, q, q)
    d.g_rett(0, 0, W, H); d.g_vert(pad, -10, H + 10, 'un solo filo a sinistra')
    d.g_testo(W + 10, y2, '← la data in mattone')
    return d, (0, 0, W, H)

def e2():
    """Gli angoli stringono solo il cognome: è il nome di famiglia a essere «messo in tavola»."""
    d = Disegno()
    cS, cD, cT = 0.4 * U, U, 0.2 * U
    dS, wS = testo(CORM, 'STUDIO', cS, 0.5)
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    p = 0.34 * U                                  # aria tra lettere e angoli
    W = wD + 2 * p
    yS = cS
    top = yS + 0.36 * U                           # cima della cornice
    yD = top + p + cD
    bot = yD + p
    d.path(dS, (W - wS) / 2, yS); d.path(dD, p, yD)
    L = 0.4 * U
    for x, y, sx, sy in ((0, top, 1, 1), (0, bot, 1, -1), (W, bot, -1, -1)):
        d.angolo(x, y, sx, sy, L)
    q = 0.24 * U
    d.pieno(W - q, top, q, q)
    yT = bot + 0.4 * U + cT
    riga_sotto(d, p, yT, wD, cT)
    d.g_rett(0, top, W, bot - top); d.g_testo(W + 10, (top + bot) / 2, '← aria = 0,34 U su ogni lato')
    return d, (0, 0, W, yT)

def e3():
    """Il timbro con le iniziali accanto al nome: per insegna e testata del sito."""
    d = Disegno()
    c = 0.55 * U; cT = 0.18 * U
    dN, wN = testo(CORM, 'STUDIO DESIDERI', c, 0.12)
    g = 0.3 * U
    hB = c + g + cT                               # altezza del blocco di testo
    pad = 0.45 * U
    lato = hB                                     # il timbro è alto quanto il testo
    cI = lato * 0.42
    dI, wI = testo(CORM, 'SD', cI, 0.04)
    x0 = pad + lato + 0.42 * U
    W = x0 + wN + pad
    H = pad + hB + pad
    d.pieno(pad, pad, lato, lato)
    d.path(dI, pad + (lato - wI) / 2, pad + lato / 2 + cI / 2, CARTA)
    d.path(dN, x0, pad + c)
    riga_sotto(d, x0, pad + hB, wN, cT)
    angoli4(d, W, H, 0.38 * U)
    d.g_oriz(pad, -10, W + 10, 'timbro alto quanto il testo'); d.g_oriz(pad + hB, -10, W + 10)
    d.g_vert(x0, -10, H + 10)
    return d, (0, 0, W, H)

def e4():
    """Capisaldi: al posto degli angoli, quattro punti fissi come i capisaldi del rilievo."""
    d = Disegno()
    m = 0.75 * U
    W = WD + 2 * m; H = W / math.sqrt(2)
    blocco_centrato(d, (H - BH) / 2, W / 2)
    q = 0.22 * U
    for x, y in ((0, 0), (0, H - q), (W - q, H - q)):
        d.pieno(x, y, q, q, INK)
    Q = 0.34 * U
    d.pieno(W - Q, 0, Q, Q)
    d.g_rett(0, 0, W, H); d.g_testo(W / 2, -16, '1 : √2, come 01', 'middle')
    d.g_linea([(0, 0), (W, H)]); d.g_linea([(W, 0), (0, H)])
    return d, (0, 0, W, H)

def e5():
    """La targa: una lastra color mattone, come la targa sul portone dello studio."""
    d = Disegno()
    m = 0.6 * U
    W = WD + 2 * m
    H = BH + 2 * 0.62 * U
    d.pieno(0, 0, W, H, MATTONE)
    i = 0.2 * U
    d2 = Disegno(i, i)
    angoli4(d2, W - 2 * i, H - 2 * i, 0.42 * U, salta=(1,), col=CARTA)
    q = 0.24 * U
    d2.pieno(W - 2 * i - q, 0, q, q, CARTA)
    d.el += d2.el
    dD, wD = testo(CORM, 'DESIDERI', U, 0.10)
    dS, wS = testo(CORM, 'STUDIO', 0.42 * U, 0.42)
    top = 0.62 * U
    yS = top + 0.42 * U; yD = yS + 0.36 * U + U; yT = yD + 0.44 * U + 0.2 * U
    d.path(dS, (W - wS) / 2, yS, CARTA); d.path(dD, (W - wD) / 2, yD, CARTA)
    dT, wT, _ = giustifica(MONT, SOTTO, 0.2 * U, wD)
    d.path(dT, (W - wD) / 2, yT, CARTA)
    d.g_rett(i, i, W - 2 * i, H - 2 * i); d.g_testo(W + 10, i + 6, '← angoli rientrati 0,2 U')
    d.g_testo(W + 10, H / 2, 'carta su mattone: 7,25 : 1')
    return d, (0, 0, W, H)

# ====================================================================== TETTO

def f1():
    """Casa a tratti: tetto in alto, due angoli in basso. Unisce la 3 e la 7."""
    d = Disegno()
    m = 0.55 * U
    W = WD + 2 * m
    ang = 22.5
    ye = W / 2 * math.tan(math.radians(ang))
    d.linea([(0, ye), (W / 2, 0), (W, ye)], MATTONE)
    top = ye + 0.05 * U
    _, yS, yD, yT = blocco_centrato(d, top, W / 2)
    H = yT + 0.55 * U
    L = 0.55 * U
    d.angolo(0, H, 1, -1, L); d.angolo(W, H, -1, -1, L)
    d.g_rett(0, ye, W, H - ye); d.g_testo(W + 10, ye / 2, 'tetto 22,5° sopra,')
    d.g_testo(W + 10, ye / 2 + 26, 'angoli del foglio sotto')
    return d, (0, 0, W, H)

def f2():
    """La tettoia: una falda sola che sale verso destra, dove sta STUDIO."""
    d = Disegno()
    cS, cD, cT = 0.42 * U, U, 0.2 * U
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    clr = 0.14 * U
    xw = wD + 0.32 * U                            # il muro sta 0,32 U oltre la fine di DESIDERI
    k = (xw - wD + wS) / xw
    # cima di STUDIO (t) sotto la falda con aria clr; la falda parte a sinistra 0,28 U sopra DESIDERI
    t = (k * (cS + 0.36 * U - 0.28 * U) + clr) / (1 - k)
    yS = t + cS; yD = yS + 0.36 * U + cD
    yl = yD - cD - 0.28 * U
    d.path(dS, wD - wS, yS); d.path(dD, 0, yD)
    yg = yD + 0.3 * U
    d.linea([(0, yl), (xw, 0), (xw, yg)], MATTONE)
    d.linea([(0, yg), (xw, yg)], MATTONE)
    yT = yg + 0.36 * U + cT
    riga_sotto(d, 0, yT, wD, cT)
    ang = math.degrees(math.atan(yl / xw))
    d.g_testo(wD * 0.25, yl / 2 - 6, f'falda unica a {ang:.0f}°')
    d.g_vert(wD - wS, 0, yS + 10, 'STUDIO sotto il punto alto')
    d.g_oriz(yg, -15, wD + 15, 'linea di terra')
    return d, (0, 0, xw, yT)

def f3():
    """La casetta su STUDIO: un tetto piccolo e ripido solo sopra la parola più piccola."""
    d = Disegno()
    cS, cD, cT = 0.42 * U, U, 0.2 * U
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    W = WD
    sp = 0.3 * U
    half = wS / 2 + sp
    ang = 30.0
    h = half * math.tan(math.radians(ang))
    ye = h
    d.linea([(W / 2 - half, ye), (W / 2, 0), (W / 2 + half, ye)], MATTONE)
    top = ye + 0.26 * U
    _, yS, yD, yT = blocco_centrato(d, top, W / 2)
    d.g_vert(W / 2, -20, yT + 15, 'asse'); d.g_testo(W / 2 + half + 10, ye, f'← falde a {ang:.0f}°, sporto 0,3 U')
    return d, (0, 0, W, yT)

def f4():
    """Casa Desideri: nome su una riga, il tetto copre solo il cognome."""
    d = Disegno()
    c = 0.66 * U; cT = 0.2 * U
    dS, wS = testo(CORM, 'STUDIO', c, 0.14)
    dD, wD = testo(CORM, 'DESIDERI', c, 0.14)
    sp = testo(CORM, 'STUDIO DESIDERI', c, 0.14)[1] - wS - wD   # spazio vero tra le parole
    xD = wS + sp
    sporto = 0.18 * U
    ang = 18.0
    half = wD / 2 + sporto
    ye = half * math.tan(math.radians(ang))
    xc = xD + wD / 2
    d.linea([(xc - half, ye), (xc, 0), (xc + half, ye)], MATTONE)
    yN = ye + 0.22 * U + c
    d.path(dS, 0, yN); d.path(dD, xD, yN)
    yg = yN + 0.2 * U
    d.linea([(xD - sporto, yg), (xD + wD + sporto, yg)], MATTONE)
    Wt = xD + wD
    yT = yg + 0.34 * U + cT
    riga_sotto(d, 0, yT, Wt, cT)
    d.g_vert(xc, -20, yg + 10, 'asse di DESIDERI'); d.g_testo(xc + half + 10, ye, f'← falde a {ang:.0f}°')
    return d, (0, 0, Wt + sporto, yT)

def f5():
    """L'insegna: icona del tetto, filetto verticale, nome. Per la facciata e la testata del sito."""
    d = Disegno()
    c = 0.55 * U; cT = 0.18 * U
    dN, wN = testo(CORM, 'STUDIO DESIDERI', c, 0.12)
    hB = c + 0.3 * U + cT
    # icona: tetto + D + terra, alta quanto il blocco più un margine
    cI = hB * 0.9
    dI, wI = testo(CORM, 'D', cI, 0)
    half = wI / 2 + 0.22 * U
    ytop = 0
    ye = half * math.tan(math.radians(22.5))
    yb = ye + 0.16 * U + cI
    yg = yb + 0.14 * U
    Hi = yg + T / 2
    oy = (hB - Hi) / 2 if Hi < hB else 0
    xi = half
    d.linea([(xi - half, oy + ye), (xi, oy), (xi + half, oy + ye)], MATTONE)
    d.path(dI, xi - wI / 2, oy + yb)
    d.linea([(xi - half, oy + yg), (xi + half, oy + yg)], MATTONE)
    top = min(0, oy); bot = max(hB, oy + Hi)
    xr = 2 * half + 0.4 * U
    d.linea([(xr, top), (xr, bot)], INK, T * 0.8)
    x0 = xr + 0.4 * U
    ty = (top + bot) / 2 - hB / 2
    d.path(dN, x0, ty + c)
    riga_sotto(d, x0, ty + hB, wN, cT)
    d.g_oriz(top, -10, x0 + wN + 10, 'icona e testo centrati'); d.g_oriz(bot, -10, x0 + wN + 10)
    d.g_vert(xr, top - 10, bot + 10, 'filetto')
    return d, (0, top, x0 + wN, bot)

def ic_timbro():
    d = Disegno(); S = 2.2 * U
    d.pieno(0, 0, S, S)
    c = 0.95 * U
    dI, wI = testo(CORM, 'SD', c, 0.04)
    d.path(dI, (S - wI) / 2, S / 2 + c / 2, CARTA)
    return d, (0, 0, S, S)

LOGHI4 = [
    ('e1', e1, 'A sinistra', 'Impaginato come una tavola: testo allineato a un solo filo, tre angoli e il timbro. La data in mattone.'),
    ('e2', e2, 'Cornice sul cognome', 'Gli angoli stringono solo DESIDERI: il nome di famiglia è «messo in tavola».'),
    ('e3', e3, 'Timbro con le iniziali', 'Un timbro mattone con SD, accanto il nome su una riga. Perfetto per insegna e testata del sito.'),
    ('e4', e4, 'I capisaldi', 'Al posto degli angoli, quattro punti fissi come i capisaldi di un rilievo. Il più grande, in mattone, è il timbro.'),
    ('e5', e5, 'La targa', 'Una lastra color mattone, come la targa sul portone dello studio. Si fa anche in ottone o pietra.'),
    ('f1', f1, 'Casa a tratti', 'Tetto sopra e due angoli sotto: unisce la 3 e la 7 in una casa disegnata con pochi segni.'),
    ('f2', f2, 'La tettoia', 'Una falda sola che sale verso STUDIO: più moderna e meno «agenzia» del tetto a due falde.'),
    ('f3', f3, 'Casetta su STUDIO', 'Un tetto piccolo e ripido solo sopra STUDIO: il nome grande resta libero e pulito.'),
    ('f4', f4, 'Casa Desideri', 'Nome su una riga; il tetto copre solo il cognome: la casa della famiglia Desideri.'),
    ('f5', f5, "L'insegna", "Icona del tetto, filetto verticale e nome: la versione per la facciata e la testata del sito."),
    ('ic-timbro', ic_timbro, 'Icona «timbro»', 'Il timbro di 13 da solo: per favicon e profilo social.'),
]

if __name__ == '__main__':
    esporta(LOGHI4, 'out4', uguale_negativo=('e5', 'ic-timbro'))
