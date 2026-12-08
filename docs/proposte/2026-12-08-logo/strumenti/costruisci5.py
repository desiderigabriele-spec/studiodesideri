# Settimo giro: varianti del logo mandato dal cliente (STUDIO in senza grazie, DESIDERI con grazie,
# tetto e linea di terra in colore chiaro). Cambiano: caratteri, colori, posto di «DAL 1985».
import re
from costruisci import *

FONTS = {   # nome: (carattere del nome, carattere di STUDIO e riga sotto, spaziatura DESIDERI, etichetta)
    'romana':    ('cinzel-latin-500-normal.woff2',             'jost-latin-500-normal.woff2',       0.06, 'Cinzel + Jost'),
    'garamond':  ('cormorant-garamond-latin-600-normal.woff2', 'jost-latin-500-normal.woff2',       0.10, 'Cormorant Garamond + Jost'),
    'bodoni':    ('bodoni-moda-latin-500-normal.woff2',        'jost-latin-400-normal.woff2',       0.08, 'Bodoni Moda + Jost'),
    'marcellus': ('marcellus-latin-400-normal.woff2',          'montserrat-latin-500-normal.woff2', 0.08, 'Marcellus + Montserrat'),
    'playfair':  ('playfair-display-latin-500-normal.woff2',   'raleway-latin-500-normal.woff2',    0.08, 'Playfair Display + Raleway'),
    'moderno':   ('jost-latin-400-normal.woff2',               'jost-latin-500-normal.woff2',       0.10, 'Jost (solo senza grazie)'),
    'josefin':   ('josefin-sans-latin-600-normal.woff2',       'josefin-sans-latin-400-normal.woff2', 0.10, 'Josefin Sans'),
}
_cache = {}
def F(f):
    if f not in _cache: _cache[f] = Font(trova(f))
    return _cache[f]

POSIZIONI = {
    'originale': 'Come il tuo: in fondo alla riga sotto',
    'tetto': 'Dentro il tetto',
    'linea': 'In fondo alla linea di terra',
    'centro': 'Al centro della linea di terra',
    'sotto': 'Su una riga a parte, sotto',
}

PALETTE = {   # testo, accento, fondo
    'sabbia':   ('#1E2724', '#C29A64', '#F3EEE4', 'Sabbia (come il tuo)'),
    'mattone':  ('#1E2724', '#8E2B11', '#F3EEE4', 'Mattone'),
    'notte':    ('#1D2A3F', '#B08D57', '#F3EEE4', 'Blu notte e ottone'),
    'bosco':    ('#1F3A2E', '#C0643B', '#F3EEE4', 'Verde bosco e terracotta'),
    'bordeaux': ('#5E1A28', '#B08D57', '#F3EEE4', 'Bordeaux e oro'),
    'pietra':   ('#2E3534', '#7D8B8A', '#F3EEE4', 'Pietra serena'),
    'oliva':    ('#2B3024', '#7A7F4E', '#F3EEE4', 'Oliva'),
    'notturno': ('#F3EEE4', '#C29A64', '#1E2724', 'Su fondo scuro'),
    'mono':     ('#1E2724', '#1E2724', '#F3EEE4', 'Un colore solo'),
}
SCHIARISCI = {'#8E2B11': '#D9774F', '#7A7F4E': '#A9AE7A'}

TX, AC = INK, MATTONE   # segnaposto: testo e accento

def disegna(font, pos):
    fn, fs, trD, _ = FONTS[font]
    SER, SAN = F(fn), F(fs)
    d = Disegno()
    cS, cD, cT = 0.42 * U, U, 0.19 * U
    gap = 0.36 * U
    w = T * 0.9
    dD, wD = testo(SER, 'DESIDERI', cD, trD)
    dS, wS = testo(SAN, 'STUDIO', cS, 0.26)
    yS = cS; yD = cS + gap + cD
    d.path(dS, 0, yS, TX); d.path(dD, 0, yD, TX)
    ye = cS + gap / 2
    xl = wS + 0.42 * U; xr = wD; xc = (xl + xr) / 2
    ang = math.degrees(math.atan(ye / ((xr - xl) / 2)))
    d.linea([(xl, ye), (xc, 0), (xr, ye)], AC, w)
    yg = yD + 0.3 * U
    cY = cT
    dY, wY = testo(SAN, 'DAL 1985', cY, 0.3)
    g = 0.22 * U
    yT = yg + 0.36 * U + cT
    nota = ''
    if pos == 'originale':
        d.linea([(0, yg), (wD, yg)], AC, w)
        dT, _, _ = giustifica(SAN, SOTTO, cT, wD); d.path(dT, 0, yT, TX)
        fondo = yT
    else:
        cG = 0.2 * U
        dG, wG = testo(SAN, 'GEOMETRI & IMMOBILIARE', cG, 0.3)
        d.path(dG, (wD - wG) / 2, yT, TX)
        fondo = yT
        if pos == 'tetto':
            cY = 0.15 * U
            dY, wY = testo(SAN, 'DAL 1985', cY, 0.3)
            yb = ye - 0.07 * U
            # controllo: la data deve stare sotto le falde con almeno 0,1 U di aria
            meta = (xr - xl) / 2 * ((yb - cY) / ye)
            assert wY / 2 + 0.1 * U < meta, (font, 'data troppo larga per il tetto')
            d.path(dY, xc - wY / 2, yb, TX)
            d.linea([(0, yg), (wD, yg)], AC, w)
            nota = 'la data sotto il colmo, centrata sul tetto'
        elif pos == 'linea':
            d.linea([(0, yg), (wD - wY - g, yg)], AC, w)
            d.path(dY, wD - wY, yg + cY / 2, TX)
            nota = 'la linea si ferma 0,22 U prima della data'
        elif pos == 'centro':
            cx = wD / 2
            d.linea([(0, yg), (cx - wY / 2 - g, yg)], AC, w)
            d.linea([(cx + wY / 2 + g, yg), (wD, yg)], AC, w)
            d.path(dY, cx - wY / 2, yg + cY / 2, TX)
            nota = 'la data spezza la linea a metà'
        elif pos == 'sotto':
            d.linea([(0, yg), (wD, yg)], AC, w)
            yY = yT + 0.42 * U + cY
            cx = wD / 2
            d.path(dY, cx - wY / 2, yY, TX)
            tl = 0.5 * U
            d.linea([(cx - wY / 2 - g - tl, yY - cY / 2), (cx - wY / 2 - g, yY - cY / 2)], AC, w)
            d.linea([(cx + wY / 2 + g, yY - cY / 2), (cx + wY / 2 + g + tl, yY - cY / 2)], AC, w)
            fondo = yY
            nota = 'la data su una riga sua, tra due trattini'
    # guide
    d.g_oriz(0, -15, wD + 15, 'colmo = cima di STUDIO'); d.g_oriz(ye, -15, wD + 15, 'gronde a metà dello spazio')
    d.g_oriz(yD - cD, -15, wD + 15); d.g_oriz(yD, -15, wD + 15); d.g_oriz(yg, -15, wD + 15, 'linea di terra')
    d.g_vert(0, -20, fondo + 15); d.g_vert(wD, -20, fondo + 15); d.g_vert(xc, -20, ye)
    d.g_testo(xl + 10, ye + 26, f'falde a {ang:.0f}°')
    d.g_testo(-12, yD - cD / 2 + 6, 'U', 'end')
    if nota: d.g_testo(wD + 20, fondo, '← ' + nota)
    return d, (0, 0, wD, fondo)

def con_variabili(s):
    s = s.replace(f'fill="{TX}"', f'style="fill:var(--t,{TX})"')
    s = s.replace(f'stroke="{AC}"', f'style="stroke:var(--a,{AC})"')
    return s

def colora(s, t, a, f=None):
    s = s.replace(f'fill="{TX}"', f'fill="__T__"').replace(f'stroke="{AC}"', f'stroke="__A__"')
    s = s.replace('__T__', t).replace('__A__', a)
    if f:
        s = re.sub(r'(<svg [^>]*viewBox="([-\d.]+) ([-\d.]+) ([-\d.]+) ([-\d.]+)"[^>]*>)',
                   lambda m: m.group(1) + f'<rect x="{m.group(2)}" y="{m.group(3)}" width="{m.group(4)}" height="{m.group(5)}" fill="{f}"/>', s, count=1)
    return s

SCELTI = [
    ('k1', 'romana', 'sabbia', 'tetto', 'Romana · sabbia', 'Cinzel ha le maiuscole delle iscrizioni romane: è la più vicina al tuo. La data va sotto il colmo del tetto, come la data incisa su una facciata.'),
    ('k2', 'garamond', 'mattone', 'linea', 'Garamond · mattone', 'Il carattere dei giri precedenti con il tuo STUDIO senza grazie. La data chiude la linea di terra, come una quota.'),
    ('k3', 'bodoni', 'notte', 'centro', 'Bodoni · blu notte e ottone', 'Bodoni è elegante e contrastato, da studio importante. La data spezza la linea a metà, come la quota in un disegno tecnico.'),
    ('k4', 'marcellus', 'bosco', 'tetto', 'Marcellus · verde e terracotta', 'Marcellus ha le aste che si allargano alle estremità, come le lettere scolpite nella pietra. Verde bosco e terracotta: campagna toscana e coppi.'),
    ('k5', 'playfair', 'bordeaux', 'sotto', 'Playfair · bordeaux e oro', 'Più caldo e più «immobiliare di pregio». La data sta da sola sotto, tra due trattini.'),
    ('k6', 'moderno', 'pietra', 'linea', 'Moderno · pietra serena', 'Tutto senza grazie (Jost): pulito, contemporaneo, da studio tecnico. Grigio pietra serena come accento.'),
    ('k7', 'romana', 'notturno', 'centro', 'Romana · su fondo scuro', 'La 41 al contrario: scritte chiare su inchiostro, tetto sabbia. Per insegna luminosa, profilo social e sito scuro.'),
    ('k8', 'garamond', 'oliva', 'sotto', 'Garamond · oliva', 'Verde oliva al posto del sabbia: richiama gli uliveti attorno a Lamporecchio. Data a parte, sotto.'),
    ('k9', 'bodoni', 'sabbia', 'linea', 'Bodoni · sabbia', 'I colori del tuo, con il Bodoni. La data chiude la linea di terra.'),
    ('k10', 'josefin', 'mattone', 'tetto', 'Josefin · mattone', 'Josefin Sans è geometrico e un po\' anni Trenta: moderno ma con carattere. Data nel tetto.'),
]

if __name__ == '__main__':
    out = os.path.join(QUI, 'out7'); cfg = os.path.join(out, 'cfg')
    os.makedirs(cfg, exist_ok=True)
    for f in FONTS:
        for p in POSIZIONI:
            dis, box = disegna(f, p)
            open(f'{cfg}/{f}-{p}.svg', 'w').write(con_variabili(svg(dis, box, margine=0.5 * U)))
    dati = {}
    for nome, f, pal, p, titolo, perche in SCELTI:
        dis, box = disegna(f, p)
        t, a, fondo, _ = PALETTE[pal]
        base = svg(dis, box, margine=0.5 * U)
        scuro = pal == 'notturno'
        v = {
            'colore': colora(base, t, a, fondo if scuro else None),
            'costruzione': colora(svg(dis, box, guide=True, margine=0.9 * U), t, a, fondo if scuro else None),
            'uncolore': colora(base, '#1E2724', '#1E2724'),
            'negativo': colora(base, '#F3EEE4', SCHIARISCI.get(a, a)),
        }
        for k, s in v.items():
            open(f'{out}/{nome}-{k}.svg', 'w').write(s)
        dati[nome] = {'titolo': titolo, 'perche': perche + f' Caratteri: {FONTS[f][3]}.', **v}
    json.dump(dati, open(f'{out}/dati.json', 'w'))
    json.dump({'fonts': {k: v[3] for k, v in FONTS.items()}, 'posizioni': POSIZIONI,
               'palette': {k: list(v) for k, v in PALETTE.items()}}, open(f'{out}/scelte.json', 'w'), ensure_ascii=False)
    def L(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    def r(a, b):
        a, b = L(a), L(b); return (max(a, b) + .05) / (min(a, b) + .05)
    for k, (t, a, f, n) in PALETTE.items():
        print(f'{k:9s} testo {r(t, f):5.2f}  accento {r(a, f):4.2f}')
    print('ok', len(dati))
