# Sesto giro: mix tra 28 (targa col frontone), 23 (filetto) e 24 (viti). Numerate 31–40.
from costruisci import *
from costruisci3 import lastra, vite, poligono, scambia, CHIARO

FS = T * 0.7        # filetto esterno
FS2 = T * 0.4       # filetto interno
DF = 0.1 * U        # distanza tra i due filetti

def chiuso(d, pts, col, w):
    p = ' '.join('%.2f,%.2f' % d.P(a, b) for a, b in pts)
    d.el.append(f'<polygon points="{p}" fill="none" stroke="{col}" stroke-width="{w:.2f}" stroke-linejoin="miter" stroke-miterlimit="12"/>')

def filetto_rett(d, x, y, w, h, col=CARTA):
    d.cornice(x + FS / 2, y + FS / 2, w - FS, h - FS, col, FS)
    d.cornice(x + DF + FS2 / 2, y + DF + FS2 / 2, w - 2 * DF - FS2, h - 2 * DF - FS2, col, FS2)

def viti4(d, W, H, o, r=0.1 * U, col=CARTA, x0=0, y0=0):
    for cx, cy in ((x0 + o, y0 + o), (x0 + W - o, y0 + o), (x0 + o, y0 + H - o), (x0 + W - o, y0 + H - o)):
        vite(d, cx, cy, r, col)

def frontone(d, x, y, col=CARTA, cD=U, ang=None, terra=True, sotto=True, tetto=True):
    """Il contenuto della 07/28: tetto, STUDIO nel triangolo, DESIDERI, linea di terra, riga sotto."""
    cS, cT = 0.4 * cD, 0.2 * cD
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.30)
    b, clr = 0.14 * cD, 0.17 * cD
    x0 = (wD - wS) / 2
    if ang is None:
        ang = math.ceil(math.degrees(math.atan((b + cS + clr) / x0)) * 2) / 2
    ye = wD / 2 * math.tan(math.radians(ang))
    if tetto: d.linea([(x, y + ye), (x + wD / 2, y), (x + wD, y + ye)], col)
    d.path(dS, x + x0, y + ye - b, col)
    yD = y + ye + 0.36 * cD + cD
    d.path(dD, x, yD, col)
    yg = yD + 0.3 * cD
    if terra: d.linea([(x, yg), (x + wD, yg)], col)
    yT = yg + 0.36 * cD + cT
    if sotto:
        dT, _, _ = giustifica(MONT, SOTTO, cT, wD); d.path(dT, x, yT, col)
    return {'w': wD, 'h': (yT if sotto else yg) - y, 'ye': ye, 'yD': yD, 'yg': yg, 'ang': ang}

FR = None
def misure_frontone():
    global FR
    if FR is None: FR = frontone(Disegno(), 0, 0)
    return FR

def lastra_frontone(m, rapporto=2.0, col=MATTONE):
    f = misure_frontone()
    W = f['w'] + 2 * m; H = W / rapporto
    d = Disegno(); lastra(d, 0, 0, W, H, col)
    oy = (H - f['h']) / 2
    return d, W, H, oy

# ---------------------------------------------------------------------------------------------- 31
def m1():
    d, W, H, oy = lastra_frontone(0.85 * U)
    frontone(d, 0.85 * U, oy)
    viti4(d, W, H, 0.32 * U)
    d.g_testo(W / 2, -16, 'lastra 2 : 1 · viti a 0,32 U dal bordo', 'middle')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 32
def m2():
    d, W, H, oy = lastra_frontone(0.95 * U)
    frontone(d, 0.95 * U, oy)
    filetto_rett(d, 0.2 * U, 0.2 * U, W - 0.4 * U, H - 0.4 * U)
    d.g_testo(W + 10, 0.2 * U + 6, '← doppio filetto a 0,2 U dal bordo')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 33
def m3():
    d, W, H, oy = lastra_frontone(1.0 * U)
    frontone(d, 1.0 * U, oy)
    i = 0.42 * U
    filetto_rett(d, i, i, W - 2 * i, H - 2 * i)
    viti4(d, W, H, 0.21 * U, r=0.085 * U)
    d.g_testo(W + 10, 0.21 * U + 6, '← viti fuori dal filetto,')
    d.g_testo(W + 10, 0.21 * U + 32, '   filetto a 0,42 U')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- casa: geometria comune
def pentagono(W, H, gh, i):
    """Contorno a casa (tetto a due falde) rientrato di i, su un riquadro W × H con colmo alto gh sopra le gronde."""
    s = gh / (W / 2); c = math.cos(math.atan(s))
    return [(i, gh - s * i + i / c), (W / 2, i / c), (W - i, gh - s * i + i / c), (W - i, H - i), (i, H - i)]

def nome_in_casa(d, W, gh, col=CARTA, cD=U):
    """STUDIO sotto il colmo, DESIDERI e riga sotto nella parte rettangolare."""
    cS, cT = 0.4 * cD, 0.2 * cD
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.30)
    yS = gh - 0.02 * U
    d.path(dS, (W - wS) / 2, yS, col)
    yD = yS + 0.4 * cD + cD
    d.path(dD, (W - wD) / 2, yD, col)
    yT = yD + 0.44 * cD + cT
    dT, _, _ = giustifica(MONT, SOTTO, cT, wD); d.path(dT, (W - wD) / 2, yT, col)
    return yT

def geometria_casa(ang=17.0, m=0.95 * U):
    W = WD + 2 * m
    gh = W / 2 * math.tan(math.radians(ang))
    H = gh + 0.4 * U + U + 0.44 * U + 0.2 * U + 0.85 * U
    return W, gh, H

# ---------------------------------------------------------------------------------------------- 34
def m4():
    W, gh, H = geometria_casa()
    d = Disegno(); lastra(d, 0, 0, W, H)
    i = 0.22 * U
    chiuso(d, pentagono(W, H, gh, i + FS / 2), CARTA, FS)
    chiuso(d, pentagono(W, H, gh, i + DF + FS2 / 2), CARTA, FS2)
    nome_in_casa(d, W, gh + 0.25 * U)
    vite(d, 0.3 * U, 0.3 * U, 0.09 * U); vite(d, W - 0.3 * U, 0.3 * U, 0.09 * U)
    d.g_testo(W + 10, gh / 2, '← il filetto disegna la casa (17°)')
    d.g_testo(W + 10, gh / 2 + 26, '   le viti stanno nei due triangoli')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 35
def m5():
    W, gh, H = geometria_casa()
    d = Disegno()
    poligono(d, pentagono(W, H, gh, 0), MATTONE)
    i = 0.2 * U
    chiuso(d, pentagono(W, H, gh, i + FS / 2), CARTA, FS)
    chiuso(d, pentagono(W, H, gh, i + DF + FS2 / 2), CARTA, FS2)
    nome_in_casa(d, W, gh + 0.25 * U)
    o = 0.11 * U; r = 0.075 * U
    s = gh / (W / 2)
    for cx, cy in ((o, H - o), (W - o, H - o)):
        vite(d, cx, cy, r)
    vite(d, W / 2, 0.11 * U / math.cos(math.atan(s)) + 0.02 * U, r)
    d.g_testo(W + 10, gh / 2, '← la lastra stessa è una casa (17°)')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 36
def m6():
    """Il timpano: filetto rettangolare con il triangolo del frontone appoggiato sopra, chiuso alla base."""
    m = 1.0 * U
    W = WD + 2 * m
    i = 0.42 * U
    cS = 0.36 * U
    dS, wS = testo(CORM, 'STUDIO', cS, 0.30)
    xa, xb = i + DF, W - i - DF
    b, clr = 0.15 * U, 0.16 * U
    x0 = (W - wS) / 2
    h = (b + cS + clr) * (W / 2 - xa) / (x0 - xa)          # altezza minima perché STUDIO stia dentro
    top = i + h
    ang = math.degrees(math.atan(h / (W / 2 - xa)))
    d = Disegno()
    d.path(dS, x0, top - b, CARTA)
    dD, wD = testo(CORM, 'DESIDERI', U, 0.10)
    yD = top + 0.6 * U + U
    d.path(dD, (W - wD) / 2, yD, CARTA)
    yT = yD + 0.44 * U + 0.2 * U
    dT, _, _ = giustifica(MONT, SOTTO, 0.2 * U, wD); d.path(dT, (W - wD) / 2, yT, CARTA)
    H = yT + 0.4 * U + i
    d.el.insert(0, f'<rect x="0.00" y="0.00" width="{W:.2f}" height="{H:.2f}" fill="{MATTONE}"/>')
    filetto_rett(d, i, top, W - 2 * i, H - i - top)
    d.linea([(xa, top + FS / 2), (W / 2, i), (xb, top + FS / 2)], CARTA, FS)
    viti4(d, W, H, 0.21 * U, r=0.085 * U)
    d.g_testo(W + 10, (i + top) / 2, f'← timpano a {ang:.0f}°: il minimo')
    d.g_testo(W + 10, (i + top) / 2 + 26, '   perché STUDIO stia dentro')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 37
def m7():
    """Le viti fissano la casa: stanno alle gronde e ai capi della linea di terra, non agli angoli della lastra."""
    d, W, H, oy = lastra_frontone(0.85 * U)
    x = 0.85 * U
    f = frontone(d, x, oy)
    r = 0.1 * U; g = 0.3 * U
    for cx, cy in ((x - g, oy + f['ye']), (x + f['w'] + g, oy + f['ye']), (x - g, f['yg']), (x + f['w'] + g, f['yg'])):
        vite(d, cx, cy, r)
    d.g_oriz(oy + f['ye'], -10, W + 10, 'viti alle gronde'); d.g_oriz(f['yg'], -10, W + 10, 'viti sulla linea di terra')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 38
def m8():
    """Chiara: la 33 su carta. Filetto, tetto e viti in mattone, nome in inchiostro."""
    d0, box = m3()
    m = '\n'.join(d0.el)
    m = m.replace(f'fill="{MATTONE}"/>', f'fill="{CARTA}"/>', 1)
    m = scambia(m, {CARTA: MATTONE})
    # le scritte in inchiostro: sono i <path>
    import re
    m = re.sub(r'(<path [^>]*fill=")' + MATTONE + '"', r'\1' + INK + '"', m)
    d = Disegno(); W, H = box[2], box[3]
    d.el = [f'<rect x="{FS/2:.2f}" y="{FS/2:.2f}" width="{W-FS:.2f}" height="{H-FS:.2f}" fill="{CARTA}" stroke="{MATTONE}" stroke-width="{FS:.2f}"/>']
    corpo = m.split('\n')[1:]       # tolgo la lastra
    d.el += corpo
    d.g_testo(W + 10, 12, '← bordo sottile per staccarla dal fondo')
    return d, box

# ---------------------------------------------------------------------------------------------- 39
def m9():
    """In inchiostro: la 33 su lastra scura. Il mattone resta solo nelle viti, come teste di rame."""
    d0, box = m3()
    s = '\n'.join(d0.el).replace(f'fill="{MATTONE}"', f'fill="{INK}"')
    s = s.replace(f'<circle', '<circle data-v="1"')
    import re
    s = re.sub(r'(<circle data-v="1"[^>]*fill=")' + CARTA + '"', r'\1' + CHIARO + '"', s)
    s = s.replace(' data-v="1"', '')
    d = Disegno(); d.el = s.split('\n')
    d.g_testo(box[2] + 10, 12, '← viti in mattone chiaro (4,89 : 1)')
    return d, box

# ---------------------------------------------------------------------------------------------- 40
def m10():
    """Lunga: nome su una riga sotto un tetto basso, con filetto e viti. Per facciata, sito ed email."""
    c = 0.62 * U; cT = 0.2 * U
    dN, wN = testo(CORM, 'STUDIO DESIDERI', c, 0.14)
    ang = 9.0
    ye = wN / 2 * math.tan(math.radians(ang))
    i = 0.36 * U; pad = 0.62 * U
    W = wN + 2 * (i + pad)
    yR = i + 0.42 * U
    yN = yR + ye + 0.26 * U + c
    yT = yN + 0.34 * U + cT
    H = yT + 0.42 * U + i
    d = Disegno(); lastra(d, 0, 0, W, H)
    x = i + pad
    d.linea([(x, yR + ye), (x + wN / 2, yR), (x + wN, yR + ye)], CARTA)
    d.path(dN, x, yN, CARTA)
    dT, _, _ = giustifica(MONT, SOTTO, cT, wN); d.path(dT, x, yT, CARTA)
    filetto_rett(d, i - 0.16 * U, i - 0.16 * U, W - 2 * i + 0.32 * U, H - 2 * i + 0.32 * U)
    viti4(d, W, H, 0.12 * U, r=0.07 * U)
    d.g_testo(W + 10, yR + ye / 2, f'← tetto basso, {ang:g}°')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- icona
def ic_casa():
    d = Disegno(); S = 2.2 * U
    lastra(d, 0, 0, S, S)
    i = 0.16 * U
    d.cornice(i + FS / 2, i + FS / 2, S - 2 * i - FS, S - 2 * i - FS, CARTA, FS)
    c = 0.78 * U
    dI, wI = testo(CORM, 'SD', c, 0.04)
    half = wI / 2 + 0.06 * U
    ytop = 0.46 * U
    ye = ytop + half * math.tan(math.radians(22.5))
    d.linea([(S / 2 - half, ye), (S / 2, ytop), (S / 2 + half, ye)], CARTA, T * 1.3)
    d.path(dI, (S - wI) / 2, ye + 0.2 * U + c, CARTA)
    for cx, cy in ((0.08 * U, 0.08 * U),):
        pass
    o = 0.36 * U
    for cx, cy in ((o, o), (S - o, o), (o, S - o), (S - o, S - o)):
        vite(d, cx, cy, 0.07 * U)
    return d, (0, 0, S, S)

MIX = [
    ('m1', m1, 'Frontone e viti', '28 + 24: la targa col frontone, avvitata al muro con quattro viti.'),
    ('m2', m2, 'Frontone e filetto', '28 + 23: il frontone dentro la doppia cornice incisa. La più «targa in ottone».'),
    ('m3', m3, 'Tutti e tre', '28 + 23 + 24: frontone, doppio filetto e viti negli angoli, fuori dal filetto.'),
    ('m4', m4, 'Cornice a casa', 'Il doppio filetto prende la forma della casa: tetto a due falde e muri. Le viti stanno nei due triangoli in alto.'),
    ('m5', m5, 'Lastra a casa', 'La lastra stessa ha la forma di una casa, con il filetto che la segue e tre viti: al colmo e ai piedi dei muri.'),
    ('m6', m6, 'Il timpano', 'Il frontone classico: il triangolo è chiuso alla base dalla riga del filetto, con STUDIO dentro, come sulle facciate toscane.'),
    ('m7', m7, 'Viti sulla casa', 'Le viti non stanno agli angoli della lastra, ma alle gronde e ai capi della linea di terra: fissano la casa.'),
    ('m8', m8, 'Chiara', 'La 33 su fondo carta: filetto, tetto e viti in mattone, nome in inchiostro. Per carta intestata e fondi chiari.'),
    ('m9', m9, 'In inchiostro', 'La 33 su lastra scura: il mattone resta solo nelle viti, come teste di rame.'),
    ('m10', m10, 'Lunga', 'Nome su una riga sotto un tetto basso, con filetto e viti: per facciata, testata del sito ed email.'),
    ('ic-casa', ic_casa, 'Icona «casa»', 'Lastra, filetto, viti e tetto sopra SD: per favicon e profilo social.'),
]

NEGATIVO = {'m8': {}, 'm9': {INK: '#2C3833'}}

if __name__ == '__main__':
    out = os.path.join(QUI, 'out6'); os.makedirs(out, exist_ok=True)
    dati = {}
    for nome, fn, titolo, perche in MIX:
        dis, box = fn()
        mg = 0.22 * U if nome.startswith('ic') else 0.5 * U
        col = svg(dis, box, margine=mg)
        v = {
            'colore': col,
            'costruzione': svg(dis, box, guide=True, margine=0.9 * U),
            'uncolore': scambia(col, {MATTONE: INK, CHIARO: CARTA}),
            'negativo': scambia(col, NEGATIVO.get(nome, {})),
        }
        for k, s in v.items():
            open(f'{out}/{nome}-{k}.svg', 'w').write(s)
        dati[nome] = {'titolo': titolo, 'perche': perche, **v}
    json.dump(dati, open(f'{out}/dati.json', 'w'))
    print('ok', len(dati))
