# Decimo giro: scelta del cliente (comignolo, DESIDERI maiuscolo, PROGETTI & REAL ESTATE, nessuna frase)
# su fondo blu quasi nero, con i dettagli (tetto e linea) in dieci terracotta: dal più acceso al rosso,
# più due «bruciati» che si fermano prima del marrone.
import re, json, html
from costruisci import *
import costruisci7 as c7
import costruisci6 as c6
from costruisci5 import con_variabili, colora

FONDI = {   # nome: (fondo, testo, etichetta)
    'notte':  ('#1D2A3F', '#F3EEE4', 'Blu notte'),
    'quasi':  ('#131B2B', '#F3EEE4', 'Blu quasi nero'),
    'nero':   ('#0E1420', '#F3EEE4', 'Blu nerissimo'),
    'chiaro': ('#F3EEE4', '#131B2B', 'Chiaro (per la carta)'),
}
FONDO = '#131B2B'; CREMA = '#F3EEE4'
TERRE = [   # numero, chiave, nome, colore, gruppo
    (68, 'arancio', 'Arancio cotto', '#E07A45', 'Accesi'),
    (69, 'acceso', 'Terracotta accesa', '#DA6A3A', 'Accesi'),
    (70, 'viva', 'Terracotta viva', '#CF6238', 'Classici'),
    (71, 'classica', 'Terracotta classica', '#C4623B', 'Classici'),
    (72, 'coppo', 'Coppo', '#B85A34', 'Classici'),
    (73, 'rossiccia', 'Terracotta rossiccia', '#C95440', 'Verso il rosso'),
    (74, 'rossa', 'Rosso terracotta', '#C24A36', 'Verso il rosso'),
    (75, 'mattone', 'Mattone rosso', '#B8432F', 'Verso il rosso'),
    (76, 'bruciato', 'Cotto bruciato', '#B8693F', 'Bruciati (prima del marrone)'),
    (77, 'siena', 'Terra di Siena', '#A9603A', 'Bruciati (prima del marrone)'),
]

if __name__ == '__main__':
    out = os.path.join(QUI, 'out10'); img = os.path.join(out, 'img', 'g10')
    os.makedirs(img, exist_ok=True)
    dis, box = c7.disegna('prog', 'no')
    base = svg(dis, box, margine=0.5 * U)
    open(f'{img}/vivo.svg', 'w').write(con_variabili(base))          # per lo strumento «Prova tu»
    dati = []
    for n, k, nome, col, gr in TERRE:
        scuro = colora(base, CREMA, col, FONDO)
        chiaro = colora(base, FONDO, col)
        open(f'{img}/{k}-scuro.svg', 'w').write(scuro)
        open(f'{img}/{k}-chiaro.svg', 'w').write(chiaro)
        dati.append({'n': n, 'k': k, 'nome': nome, 'col': col, 'gruppo': gr,
                     'su_scuro': round(c6.contrasto(col, FONDO), 2), 'su_carta': round(c6.contrasto(col, CREMA), 2)})
    open(f'{img}/costruzione.svg', 'w').write(colora(svg(dis, box, guide=True, margine=0.9 * U), CREMA, '#C4623B', FONDO))
    open(f'{img}/uncolore.svg', 'w').write(colora(base, FONDO, FONDO))
    json.dump({'terre': dati, 'fondi': FONDI}, open(f'{out}/dati.json', 'w'), ensure_ascii=False)
    for d in dati: print(d['n'], d['nome'], d['su_scuro'], d['su_carta'])
    print('testo crema su quasi nero', round(c6.contrasto(CREMA, FONDO), 2))

# linee più spesse (1,4 T invece di 0,9 T): stesso disegno, cambia solo lo spessore di tetto e linea di terra
SPESSO = '%.2f' % (T * 1.4)
if __name__ == '__main__':
    for f in os.listdir(img):
        if f.endswith('.svg') and '-spesso' not in f and f not in ('costruzione.svg', 'uncolore.svg'):
            s = open(f'{img}/{f}').read().replace('stroke-width="%.2f"' % (T * 0.9), f'stroke-width="{SPESSO}"')
            open(f'{img}/{f[:-4]}-spesso.svg', 'w').write(s)
    print('spesso', SPESSO)
