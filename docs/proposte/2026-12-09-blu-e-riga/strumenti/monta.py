# Monta la pagina di prova: fondo bianco puro, cinque blu da confrontare, tre scritture della riga sotto il logo.
# Prima si lancia loghi.py (disegna i loghi), poi questo: python3 monta.py
import os, json
QUI = os.path.dirname(os.path.abspath(__file__))
leggi = lambda n: open(f'{QUI}/{n}').read()
BLU = [   # colore, nome, com'è
    ('#06090F', 'Quasi nero', 'Quello di adesso, per confronto'),
    ('#0A1220', 'Blu fondo', 'Appena più blu: la differenza è piccola'),
    ('#0C182C', 'Blu marina scuro', 'Si vede che è blu, resta scuro'),
    ('#0F1E38', 'Blu marina', 'Blu deciso'),
    ('#122544', 'Blu reale scuro', 'Il più blu e il più chiaro dei cinque'),
]
APRE = 2          # il blu con cui si apre la prova (quello consigliato)
CREMA, MATTONE, COTTO, BIANCO = '#F3EEE4', '#B8432F', '#E3866C', '#FFFFFF'
def lum(h):
    r = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r = [c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4 for c in r]
    return .2126 * r[0] + .7152 * r[1] + .0722 * r[2]
def con(a, b):   # contrasto secondo WCAG 2.1
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + .05) / (y + .05)
it = lambda v: f'{v:.1f}'.replace('.', ',')
loghi = json.load(open(f'{QUI}/loghi.json'))
bottoni = ''.join(f'<button type="button" data-b="{i}"><i style="background:{c}"></i>{i + 1}</button>' for i, (c, n, d) in enumerate(BLU))
carte = ''.join(
    f'<button type="button" class="tono" data-b="{i}" style="--b:{c}"><span class="su"><span class="et">Dal 1985</span><span class="tit">Studio Desideri</span><span class="tetto"></span></span>'
    f'<span class="dentro"><span class="et">Etichetta</span><span class="tit">Titolo sul bianco</span><b>{i + 1} · {n}</b><small>{c} · {d}. Tetto rosso mattone sul blu: {it(con(c, MATTONE))} : 1</small></span></button>'
    for i, (c, n, d) in enumerate(BLU))
tabella = '\n'.join(
    f'    <tr><td>{i + 1} · {n} {c}</td><td>{it(con(c, BIANCO))} : 1</td><td>{it(con(c, CREMA))} : 1</td><td>{it(con(c, MATTONE))} : 1{"" if con(c, MATTONE) >= 3 else " (sotto 3)"}</td><td>{it(con(c, COTTO))} : 1</td></tr>'
    for i, (c, n, d) in enumerate(BLU))
c, n, d = BLU[APRE]
testa = f'''<!doctype html>
<html lang="it" data-riga="ip">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="{c}">
<title>Studio Desideri · il blu e la riga del logo</title>
<meta name="claude:search" content="Studio Desideri: fondo bianco puro, cinque blu a confronto per testata e scritte (dal quasi nero a un blu più acceso) e tre scritture della riga sotto il logo con immobiliare e progettazione.">
<style>
{leggi('stile.css')}</style>
</head>
<body>
'''
corpo = leggi('corpo.html')
for k, v in (('{{LOGO_IP}}', loghi['ip']), ('{{LOGO_IEP}}', loghi['iep']), ('{{LOGO_GIP}}', loghi['gip']), ('{{BOTTONI_BLU}}', bottoni), ('{{CARTE_BLU}}', carte),
             ('{{RIGHE_TABELLA}}', tabella), ('{{CONSIGLIO_BLU}}', f'Il {APRE + 1}, «{n}» {c}.'), ('{{C_MATTONE}}', it(con(c, MATTONE)))):
    assert k in corpo, k
    corpo = corpo.replace(k, v)
assert '{{' not in corpo
coda = '''
<script>
/* La prova: il blu e la riga del logo si cambiano dalla barra gialla o toccando i riquadri. Scritto qui, nessuna libreria. */
(function(){
  var B=''' + json.dumps([c for c, n, d in BLU]) + ''', blu=''' + str(APRE) + ''', riga='ip', R=document.documentElement;
  var q=new URLSearchParams(location.search), x=parseInt(q.get('blu'),10); if(x>=1&&x<=B.length) blu=x-1;
  if(['ip','iep','gip'].indexOf(q.get('riga'))>=0) riga=q.get('riga');
  var bb=document.querySelectorAll('[data-b]'), rr=document.querySelectorAll('[data-r]'), tema=document.querySelector('meta[name="theme-color"]');
  function metti(){
    R.style.setProperty('--notte',B[blu]); R.setAttribute('data-riga',riga); tema.setAttribute('content',B[blu]);
    [].forEach.call(bb,function(e){ e.setAttribute('aria-pressed',String(+e.getAttribute('data-b')===blu)); });
    [].forEach.call(rr,function(e){ e.setAttribute('aria-pressed',String(e.getAttribute('data-r')===riga)); });
  }
  [].forEach.call(bb,function(e){ e.addEventListener('click',function(){ blu=+e.getAttribute('data-b'); metti(); }); });
  [].forEach.call(rr,function(e){ e.addEventListener('click',function(){ riga=e.getAttribute('data-r'); metti(); }); });
  metti();
})();
</script>
</body>
</html>
'''
open(f'{QUI}/../index.html', 'w').write(testa + corpo + coda)
print('ok', len(testa + corpo + coda))
