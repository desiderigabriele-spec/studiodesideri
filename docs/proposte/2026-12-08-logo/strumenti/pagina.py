import json, html, sys
CART, MOD, USCITA, BASE, CONS, IMG = sys.argv[1:7]
d = json.load(open(CART + '/dati.json'))
LOG = [k for k in d if not k.startswith('ic')]
NUM = {k: f'{i+int(BASE):02d}' for i, k in enumerate(LOG)}
def img(k, v, alt, extra=''):
    return f'<img src="img/{IMG}/{k}-{v}.svg" alt="{html.escape(alt)}" loading="lazy"{extra}>'
foglio = ''.join(
    f'<figure class="f{" cons" if k==CONS else ""}"><span class="n">{NUM[k]}</span>{img(k,"colore",d[k]["titolo"])}<figcaption>{NUM[k]} · {d[k]["titolo"]}</figcaption></figure>'
    for k in LOG)
def scheda(k):
    v = d[k]; c = ' consiglio' if k == CONS else ''
    return f'''<article class="logo{c}" id="{k}">
  <div class="vista">{img(k,"colore",v["titolo"])}</div>
  <div class="t"><b>{NUM[k]} · {v["titolo"]}</b><span>{v["perche"]}</span>
  <details><summary>Mostra le misure</summary>{img(k,"costruzione","Costruzione di "+v["titolo"]+": griglia e misure")}</details></div>
</article>'''
schede_a = ''.join(scheda(k) for k in LOG[:5])
schede_b = ''.join(scheda(k) for k in LOG[5:])
scuro = ''.join(f'<figure>{img(k,"negativo",d[k]["titolo"]+" su fondo scuro")}<figcaption>{NUM[k]}</figcaption></figure>' for k in LOG)
unco = ''.join(f'<figure>{img(k,"uncolore",d[k]["titolo"]+" a un colore")}<figcaption>{NUM[k]}</figcaption></figure>' for k in LOG)
def piccoli(k):
    return f'<div class="riga-p"><b>{NUM[k]}</b>' + ''.join(f'{img(k,"colore",d[k]["titolo"], f" style=\"width:{w}px\"")}' for w in (240,160,110)) + '</div>'
picc = ''.join(piccoli(k) for k in LOG)
page = open(MOD).read()
for a, b in (('{{FOGLIO}}', foglio), ('{{SCHEDE_A}}', schede_a), ('{{SCHEDE_B}}', schede_b), ('{{SCURO}}', scuro), ('{{UNCO}}', unco), ('{{PICCOLI}}', picc)):
    page = page.replace(a, b)
open(USCITA, 'w').write(page)
print(len(page))
