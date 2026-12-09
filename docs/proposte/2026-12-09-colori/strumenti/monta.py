# Monta la pagina dei colori: logo scelto, note sulla ricerca e consiglio dentro il modello.
# Si lancia da qui: python3 monta.py
import os
QUI = os.path.dirname(os.path.abspath(__file__))
leggi = lambda n: open(f'{QUI}/{n}').read()
m = leggi('modello.html')
APRE = 1   # il fondo con cui si apre la prova: 0 bianco puro, 1 bianco caldo, 2 crema, 3 bianco freddo
for k, v in (('{{LOGO}}', open(f'{QUI}/../../2026-12-08-logo/finale/logo-animato.svg').read()), ('{{RICERCA}}', leggi('ricerca.html')),
             ('{{CONSIGLIO}}', leggi('consiglio.html')), ('{{APRE}}', str(APRE))):
    assert m.count(k) == 1, k
    m = m.replace(k, v)
open(f'{QUI}/../index.html', 'w').write(m)
print('ok', len(m))
