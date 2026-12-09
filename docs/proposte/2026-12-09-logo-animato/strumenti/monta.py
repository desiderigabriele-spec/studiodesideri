# Monta la pagina: mette dentro il modello il logo scelto e il codice delle animazioni.
# Si lancia da qui: python3 monta.py
import os
QUI = os.path.dirname(os.path.abspath(__file__))
logo = open(f'{QUI}/../../2026-12-08-logo/finale/logo-animato.svg').read()
m = open(f'{QUI}/modello.html').read()
for k, v in (('{{LOGO}}', logo), ('{{SCRIPT}}', open(f'{QUI}/animazioni.js').read())):
    assert m.count(k) == 1, k
    m = m.replace(k, v)
open(f'{QUI}/../index.html', 'w').write(m)
print('ok', len(m))
