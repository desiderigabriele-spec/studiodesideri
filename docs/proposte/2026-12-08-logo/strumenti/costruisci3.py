# Quinto giro: dieci varianti della targa (15). Usa gli strumenti di costruisci.py e costruisci2.py.
import re
from costruisci import *
from costruisci2 import angoli4
from costruisci import b2 as _frontone

CHIARO = '#D9774F'          # mattone chiaro, solo su fondo scuro
CARTA2 = '#F3EEE5'          # stessa carta, ma resta chiara quando si scambiano i colori (scritte sulla fascia)

def lastra(d, x, y, w, h, col=MATTONE):
    d.pieno(x, y, w, h, col)

def vite(d, cx, cy, r, col=CARTA):
    x, y = d.P(cx, cy)
    d.el.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{col}"/>')

def poligono(d, pts, col=MATTONE):
    p = ' '.join('%.2f,%.2f' % d.P(a, b) for a, b in pts)
    d.el.append(f'<polygon points="{p}" fill="{col}"/>')

def nome_centrato(d, W, top, col=CARTA, cS=0.42 * U, cD=U, cT=0.2 * U, g1=0.36 * U, g2=0.44 * U):
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    yS = top + cS; yD = yS + g1 + cD; yT = yD + g2 + cT
    d.path(dS, (W - wS) / 2, yS, col); d.path(dD, (W - wD) / 2, yD, col)
    dT, _, _ = giustifica(MONT, SOTTO, cT, wD)
    d.path(dT, (W - wD) / 2, yT, col)
    return yS, yD, yT

# ---------------------------------------------------------------------------------------------- 21
def t1():
    """La 15 messa in proporzione: lastra 2 : 1, angoli e timbro misurati sul testo."""
    d = Disegno()
    m = 0.8 * U
    W = WD + 2 * m; H = W / 2
    lastra(d, 0, 0, W, H)
    nome_centrato(d, W, (H - BH) / 2)
    i = 0.22 * U; L = 0.45 * U
    d2 = Disegno(i, i); angoli4(d2, W - 2 * i, H - 2 * i, L, salta=(1,), col=CARTA)
    q = 0.26 * U; d2.pieno(W - 2 * i - q, 0, q, q, CARTA); d.el += d2.el
    d.g_rett(0, 0, W, H); d.g_testo(W / 2, -16, 'lastra 2 : 1 (due quadrati)', 'middle')
    d.g_vert(H, 0, H); d.g_vert(W - H, 0, H)
    d.g_rett(i, i, W - 2 * i, H - 2 * i); d.g_testo(W + 10, i + 6, '← angoli rientrati 0,22 U')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 22
def t2():
    """Due colori: lastra inchiostro per il nome, fascia mattone per la riga sotto."""
    d = Disegno()
    m = 0.8 * U
    W = WD + 2 * m
    cS, cD = 0.42 * U, U
    p = 0.6 * U
    h1 = p + cS + 0.36 * U + cD + p
    h2 = 0.68 * U
    H = h1 + h2
    lastra(d, 0, 0, W, h1, INK); lastra(d, 0, h1, W, h2, MATTONE)
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    d.path(dS, (W - wS) / 2, p + cS, CARTA); d.path(dD, (W - wD) / 2, p + cS + 0.36 * U + cD, CARTA)
    cT = 0.2 * U
    dT, _, _ = giustifica(MONT, SOTTO, cT, wD)
    d.path(dT, (W - wD) / 2, h1 + h2 / 2 + cT / 2, CARTA2)
    d.g_oriz(h1, -10, W + 10, 'fascia = 0,68 U'); d.g_testo(W + 10, h1 / 2, 'carta su inchiostro 13 : 1')
    d.g_testo(W + 10, h1 + h2 / 2 + 26, 'carta su mattone 7,25 : 1')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 23
def t3():
    """Filetto: una cornice sottile incisa dentro la lastra, come le targhe in ottone."""
    d = Disegno()
    m = 0.85 * U
    W = WD + 2 * m; H = W / 2
    lastra(d, 0, 0, W, H)
    i = 0.2 * U
    d.cornice(i + T * 0.35, i + T * 0.35, W - 2 * i - T * 0.7, H - 2 * i - T * 0.7, CARTA, T * 0.7)
    i2 = i + 0.1 * U
    d.cornice(i2 + T * 0.2, i2 + T * 0.2, W - 2 * i2 - T * 0.4, H - 2 * i2 - T * 0.4, CARTA, T * 0.4)
    nome_centrato(d, W, (H - BH) / 2)
    d.g_testo(W + 10, i + 6, '← doppio filetto: 0,2 U e 0,3 U dal bordo')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 24
def t4():
    """Le viti: quattro punti chiari, come una targa avvitata al muro."""
    d = Disegno()
    m = 0.85 * U
    W = WD + 2 * m; H = W / 2
    lastra(d, 0, 0, W, H)
    nome_centrato(d, W, (H - BH) / 2)
    o = 0.32 * U; r = 0.1 * U
    for cx, cy in ((o, o), (W - o, o), (o, H - o), (W - o, H - o)):
        vite(d, cx, cy, r)
    d.g_vert(o, -10, H + 10, 'viti a 0,32 U dal bordo')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 25
def t5():
    """In piedi: la targa verticale accanto al portone, in proporzione 1 : √2."""
    d = Disegno()
    cD = 0.72 * U
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    m = 0.6 * U
    W = wD + 2 * m; H = W * math.sqrt(2)
    lastra(d, 0, 0, W, H)
    cI = 1.6 * U
    dI, wI = testo(CORM, 'SD', cI, 0.04)
    cS = 0.3 * U; cT = 0.16 * U
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    d1, w1, _ = giustifica(MONT, 'GEOMETRI & IMMOBILIARE', cT, wD)
    d2, w2 = testo(MONT, 'DAL 1985', cT, 0.3)
    blocco = cI + 0.6 * U + 0.6 * U + cS + 0.22 * U + cD + 0.34 * U + cT + 0.22 * U + cT
    top = (H - blocco) / 2
    y = top + cI; d.path(dI, (W - wI) / 2, y, CARTA)
    y += 0.6 * U; lw = wD * 0.3
    d.linea([((W - lw) / 2, y), ((W + lw) / 2, y)], CARTA, T * 0.7)
    y += 0.6 * U + cS; d.path(dS, (W - wS) / 2, y, CARTA)
    y += 0.22 * U + cD; d.path(dD, (W - wD) / 2, y, CARTA)
    y += 0.34 * U + cT; d.path(d1, (W - wD) / 2, y, CARTA)
    y += 0.22 * U + cT; d.path(d2, (W - w2) / 2, y, CARTA)
    i = 0.2 * U
    d2_ = Disegno(i, i); angoli4(d2_, W - 2 * i, H - 2 * i, 0.4 * U, col=CARTA); d.el += d2_.el
    d.g_rett(0, 0, W, H); d.g_testo(W + 10, H / 2, '← altezza = larghezza × √2')
    d.g_vert(W / 2, -10, H + 10, 'asse')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 26
def t6():
    """Lunga: il nome su una riga, per la facciata e la testata del sito."""
    d = Disegno()
    c = 0.62 * U; cT = 0.2 * U
    dN, wN = testo(CORM, 'STUDIO DESIDERI', c, 0.14)
    pad = 0.62 * U
    W = wN + 2 * pad
    yN = pad + c; yT = yN + 0.34 * U + cT; H = yT + pad
    lastra(d, 0, 0, W, H)
    d.path(dN, pad, yN, CARTA)
    dT, _, _ = giustifica(MONT, SOTTO, cT, wN); d.path(dT, pad, yT, CARTA)
    i = 0.18 * U
    d2 = Disegno(i, i); angoli4(d2, W - 2 * i, H - 2 * i, 0.36 * U, salta=(1,), col=CARTA)
    q = 0.2 * U; d2.pieno(W - 2 * i - q, 0, q, q, CARTA); d.el += d2.el
    d.g_vert(pad, -10, H + 10, 'margine = altezza delle lettere')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 27
def t7():
    """Targa e cartiglio: la lastra divisa in caselle come la tabella di una tavola tecnica."""
    d = Disegno()
    cS, cD, cT = 0.42 * U, U, 0.17 * U
    dD, wD = testo(CORM, 'DESIDERI', cD, 0.10)
    dS, wS = testo(CORM, 'STUDIO', cS, 0.42)
    p = 0.5 * U; col = 1.1 * U
    W = p + wD + p + col
    h1 = p + cS + 0.34 * U + cD + p; h2 = 0.66 * U; H = h1 + h2
    lastra(d, 0, 0, W, H)
    i = 0.0
    lw = T * 0.7
    d.linea([(0, h1), (W, h1)], CARTA, lw); d.linea([(W - col, 0), (W - col, h1)], CARTA, lw)
    d.path(dS, p, p + cS, CARTA); d.path(dD, p, p + cS + 0.34 * U + cD, CARTA)
    q = 0.36 * U; d.pieno(W - col / 2 - q / 2, h1 / 2 - q / 2, q, q, CARTA)
    celle = ['GEOMETRI', 'IMMOBILIARE', 'DAL 1985']
    larg = [testo(MONT, c, cT, 0.16)[1] for c in celle]
    spazio = (W - sum(larg)) / 3; x = 0
    for k, c in enumerate(celle):
        dc, wc = testo(MONT, c, cT, 0.16); cw = wc + spazio
        d.path(dc, x + (cw - wc) / 2, h1 + h2 / 2 + cT / 2, CARTA)
        if k < 2: d.linea([(x + cw, h1), (x + cw, H)], CARTA, lw)
        x += cw
    d.g_testo(W + 10, h1 / 2 + 6, '← casella del timbro')
    d.g_testo(W + 10, h1 + h2 / 2 + 6, '← tre campi')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 28
def t8():
    """Targa col frontone: la 3 incisa sulla lastra."""
    f, (x0, y0, x1, y1) = _frontone()
    m = 0.8 * U
    W = (x1 - x0) + 2 * m; H = W / 2
    oy = (H - (y1 - y0)) / 2
    d = Disegno()
    lastra(d, 0, 0, W, H)
    corpo = '\n'.join(f.el).replace(f'"{INK}"', f'"{CARTA}"').replace(f'"{MATTONE}"', f'"{CARTA}"')
    d.el.append(f'<g transform="translate({m:.2f} {oy:.2f})">{corpo}</g>')
    d.g_rett(0, 0, W, H); d.g_testo(W / 2, -16, 'lastra 2 : 1, frontone come 07', 'middle')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 29
def t9():
    """Incisa: solo il bordo, doppio, in mattone. Leggera, per carta intestata e fondi chiari."""
    d = Disegno()
    m = 0.85 * U
    W = WD + 2 * m; H = W / 2
    s1 = T * 1.6
    d.cornice(s1 / 2, s1 / 2, W - s1, H - s1, MATTONE, s1)
    i = 0.16 * U
    d.cornice(i, i, W - 2 * i, H - 2 * i, MATTONE, T * 0.5)
    nome_centrato(d, W, (H - BH) / 2, col=INK)
    d.g_testo(W + 10, 12, '← bordo esterno 1,6 filetti, interno mezzo')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- 30
def t10():
    """L'angolo tagliato: alla lastra manca un quadrato in alto a destra. Il timbro diventa un vuoto (come 04)."""
    d = Disegno()
    m = 0.8 * U
    W = WD + 2 * m; H = W / 2
    q = 0.62 * U
    poligono(d, [(0, 0), (W - q, 0), (W - q, q), (W, q), (W, H), (0, H)])
    nome_centrato(d, W, (H - BH) / 2)
    i = 0.22 * U
    d2 = Disegno(i, i); angoli4(d2, W - 2 * i, H - 2 * i, 0.45 * U, salta=(1,), col=CARTA); d.el += d2.el
    d.g_rett(W - q, 0, q, q); d.g_testo(W + 10, q / 2 + 6, '← quadrato tolto: 0,62 U')
    return d, (0, 0, W, H)

# ---------------------------------------------------------------------------------------------- icona
def ic_targa():
    d = Disegno(); S = 2.2 * U
    lastra(d, 0, 0, S, S)
    c = 0.9 * U
    dI, wI = testo(CORM, 'SD', c, 0.04)
    d.path(dI, (S - wI) / 2, S / 2 + c / 2, CARTA)
    o = 0.26 * U; r = 0.085 * U
    for cx, cy in ((o, o), (S - o, o), (o, S - o), (S - o, S - o)):
        vite(d, cx, cy, r)
    return d, (0, 0, S, S)

TARGHE = [
    ('t1', t1, 'Targa classica', 'La 15 messa in proporzione: lastra 2 : 1 (due quadrati), angoli e timbro misurati sul testo.'),
    ('t2', t2, 'Due colori', 'Lastra inchiostro per il nome e una fascia mattone per la riga sotto. Più seria e più contrastata.'),
    ('t3', t3, 'Il filetto', 'Doppia cornice sottile incisa dentro la lastra, come le targhe in ottone degli studi professionali.'),
    ('t4', t4, 'Le viti', 'Quattro punti chiari negli angoli: una targa avvitata al muro. Il segno più semplice e più «vero».'),
    ('t5', t5, 'In piedi', 'Targa verticale in proporzione 1 : √2, con le iniziali grandi: quella accanto al portone o al campanello.'),
    ('t6', t6, 'Lunga', 'Il nome su una riga: per la facciata, la testata del sito e la firma email.'),
    ('t7', t7, 'Targa e cartiglio', 'La lastra divisa in caselle come la tabella di una tavola tecnica, con la casella del timbro.'),
    ('t8', t8, 'Targa col frontone', 'Il tetto della 07 inciso sulla lastra: geometra e casa insieme.'),
    ('t9', t9, 'Incisa', 'Solo il bordo, doppio, in mattone, e il nome in inchiostro. Leggera, per carta intestata e fondi chiari.'),
    ('t10', t10, "L'angolo tagliato", 'Alla lastra manca un quadrato in alto a destra: il timbro diventa un vuoto, come il quarto angolo della 04.'),
    ('ic-targa', ic_targa, 'Icona «targa»', 'Quadrato mattone con SD e le quattro viti: per favicon e profilo social.'),
]

def scambia(s, mappa):
    return re.sub(r'"(#[0-9A-Fa-f]{6})"', lambda m: f'"{mappa.get(m.group(1), m.group(1))}"', s)

NEGATIVO = {'t2': {INK: CARTA, CARTA: INK}, 't9': {MATTONE: CHIARO, INK: CARTA}}

if __name__ == '__main__':
    out = os.path.join(QUI, 'out5'); os.makedirs(out, exist_ok=True)
    dati = {}
    for nome, fn, titolo, perche in TARGHE:
        dis, box = fn()
        mg = 0.22 * U if nome.startswith('ic') else 0.5 * U
        col = svg(dis, box, margine=mg)
        v = {
            'colore': col,
            'costruzione': svg(dis, box, guide=True, margine=0.9 * U),
            'uncolore': scambia(col, {MATTONE: INK}),
            'negativo': scambia(col, NEGATIVO.get(nome, {})),
        }
        for k, s in v.items():
            open(f'{out}/{nome}-{k}.svg', 'w').write(s)
        dati[nome] = {'titolo': titolo, 'perche': perche, **v}
    json.dump(dati, open(f'{out}/dati.json', 'w'))
    print('ok', len(dati))
