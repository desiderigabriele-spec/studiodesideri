# Logo scelto il 9 dicembre 2026: comignolo, DESIDERI maiuscolo, data nel tetto,
# scritte crema su blu quasi nero, tetto e linea 75 · Mattone rosso.
# Scelte del cliente dopo la prova della pagina iniziale (9 dicembre 2026): riga «GEOMETRI · IMMOBILIARE · PARTNER»
# (in inglese sarà REAL ESTATE: chiave 'partner') e fondo «Quasi nero» #06090F al posto di #131B2B.
# Scelte successive, sempre del 9 dicembre 2026: riga «IMMOBILIARE · PROGETTAZIONE» (i partner avranno una sezione del sito)
# e blu «Blu marina» #0F1E38, meno nero e più blu.
import re, json
from costruisci import *
import costruisci7 as c7
from costruisci5 import con_variabili, colora
BLU, CREMA, MATTONE = '#0F1E38', '#F3EEE4', '#B8432F'
NOMI = ['studio', 'nome', 'tetto', 'terra', 'comignolo', 'data', 'riga']   # ordine degli elementi nel disegno
if __name__ == '__main__':
    out = os.path.join(QUI, '..', 'finale'); os.makedirs(out, exist_ok=True)
    dis, box = c7.disegna('ip', 'no')
    base = svg(dis, box, margine=0.5 * U)
    open(f'{out}/logo-su-blu.svg', 'w').write(colora(base, CREMA, MATTONE, BLU))
    open(f'{out}/logo-per-fondi-scuri.svg', 'w').write(colora(base, CREMA, MATTONE))
    open(f'{out}/logo-per-fondi-chiari.svg', 'w').write(colora(base, BLU, MATTONE))
    open(f'{out}/logo-un-colore-blu.svg', 'w').write(colora(base, BLU, BLU))
    open(f'{out}/logo-un-colore-crema.svg', 'w').write(colora(base, CREMA, CREMA))
    # versione da animare dentro la pagina: margine minimo, un nome per ogni pezzo
    s = con_variabili(svg(dis, box, margine=0.08 * U))
    i = iter(NOMI)
    s = re.sub(r'<(path|polyline) ', lambda m: f'<{m.group(1)} class="l-{next(i)}" ', s)
    s = s.replace(' role="img" aria-label="Studio Desideri"', ' class="logo" role="img" aria-label="Studio Desideri, immobiliare e progettazione, dal 1985"')
    open(f'{out}/logo-animato.svg', 'w').write(s)
    print(re.search(r'viewBox="([^"]*)"', s).group(1), len(s))
