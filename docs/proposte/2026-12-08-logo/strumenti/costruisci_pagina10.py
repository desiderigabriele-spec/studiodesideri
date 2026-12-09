# Pagina del decimo giro: dieci terracotta su blu quasi nero.
import json, re, html
m = open('modello9.html').read()
head = m[:m.index('<body>')]
head = head.replace('<title>Studio Desideri · logo, i colori della ricerca</title>', '<title>Studio Desideri · logo, blu e terracotta</title>')
head = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Logo di uno studio di geometri e immobiliare su fondo blu quasi nero con tetto e linea in terracotta: dieci tonalità di terracotta dalla più accesa al rosso, con contrasti, versione chiara per la carta e uno strumento per provare fondo, colore e spessore.">', head)
head = head.replace('</style>', """.scala{display:grid;grid-template-columns:repeat(5,1fr);gap:.35rem;margin:1rem 0}
.scala div{aspect-ratio:1;border-radius:.4rem;display:flex;align-items:flex-end;justify-content:center;font-size:.75rem;font-weight:700;color:#F3EEE4;padding-bottom:.3rem}
.gruppo{font-size:.8125rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--grigio);margin:1.75rem 0 .5rem}
.coppia{border:1px solid var(--riga);background:#fff;margin-bottom:1rem}
.coppia .s{background:#131B2B;padding:1rem}
.coppia .c{background:var(--carta);padding:1rem;border-top:1px solid var(--riga)}
.coppia img{width:100%;height:auto}
.coppia .t{padding:.75rem 1rem;font-size:.9375rem}
.coppia .t b{display:block;font-size:1.0625rem}
.coppia .t i{display:inline-block;width:1rem;height:1rem;border-radius:50%;vertical-align:-2px;margin-right:.35rem}
.coppia.cons{outline:2px solid var(--mattone)}
.coppia .bassa{color:#8A5A00}
.cfg-vista{min-height:10rem}
@media (min-width:52rem){.coppie{display:grid;grid-template-columns:1fr 1fr;gap:1rem}}
</style>""")
D = json.load(open('out10/dati.json'))
T = D['terre']
CONS, SEC = 71, 73
scala = ''.join(f'<div style="background:{t["col"]}" title="{t["nome"]}">{t["n"]}</div>' for t in T)
def coppia(t):
    nota_c = f'{t["su_carta"]:.1f} : 1'.replace('.', ',')
    nota_s = f'{t["su_scuro"]:.1f} : 1'.replace('.', ',')
    bassa = ' <span class="bassa">(sotto 3 : 1: sulla carta si vede poco)</span>' if t['su_carta'] < 3 else ''
    extra = ' · consigliato' if t['n'] == CONS else (' · seconda scelta' if t['n'] == SEC else '')
    return (f'<article class="coppia{" cons" if t["n"] == CONS else ""}" id="t{t["n"]}">'
            f'<div class="s"><img src="img/g10/{t["k"]}-scuro.svg" alt="Logo {t["n"]} su blu quasi nero, dettagli {t["nome"]}" loading="lazy"></div>'
            f'<div class="c"><img src="img/g10/{t["k"]}-chiaro.svg" alt="Logo {t["n"]} su fondo chiaro" loading="lazy"></div>'
            f'<div class="t"><b><i style="background:{t["col"]}"></i>{t["n"]} · {t["nome"]}{extra}</b>'
            f'{t["col"]} · contrasto sul blu {nota_s} · sulla carta {nota_c}{bassa}</div></article>')
gruppi = ''
ultimo = None
for t in T:
    if t['gruppo'] != ultimo:
        if ultimo: gruppi += '</div>'
        gruppi += f'<p class="gruppo">{t["gruppo"]}</p><div class="coppie">'
        ultimo = t['gruppo']
    gruppi += coppia(t)
gruppi += '</div>'
dati_js = json.dumps({'terre': [[t['n'], t['nome'], t['col']] for t in T], 'fondi': D['fondi']}, ensure_ascii=False)
body = f'''<body>
<header>
  <p class="m">Logo · blu e terracotta · 9 dicembre 2026</p>
  <h1>Blu quasi nero e terracotta</h1>
  <p>La tua scelta: <strong>tetto col comignolo, DESIDERI maiuscolo, data nel tetto, «PROGETTI &amp; REAL ESTATE», nessuna frase</strong>. Fondo <strong>blu quasi nero</strong> (#131B2B), scritte crema, e tetto e linea in terracotta.</p>
  <p>Qui sotto trovi dieci terracotta (68–77): dal più acceso, verso il rosso, e due «bruciati» che si fermano prima del marrone. Ogni logo è mostrato due volte: sul blu (la versione principale) e sul chiaro (per carta intestata, documenti, timbri).</p>
  <div class="scala">{scala}</div>
  <p class="nota">Ho lasciato fuori due colori: il <strong>rosso pompeiano</strong> (#B03A2E), perché sul blu scuro scende sotto 3 : 1 e il tetto quasi sparisce, e il <strong>marrone</strong> vero, come mi hai detto. Le scritte crema sul blu quasi nero hanno contrasto 14,9 : 1.</p>
</header>
<main>
  <h2>I dieci terracotta</h2>
  {gruppi}

  <h2>Prova tu</h2>
  <p>Scegli il fondo, il terracotta e lo spessore di tetto e linea. Con le linee più spesse la differenza tra i colori si vede meglio, e il logo regge meglio in piccolo.</p>
  <div class="cfg">
    <div id="cfg-vista" class="cfg-vista" aria-live="polite"></div>
    <fieldset><legend>Fondo</legend><div class="opz" id="o-fondo"></div></fieldset>
    <fieldset><legend>Terracotta</legend><div class="opz" id="o-terra"></div></fieldset>
    <fieldset><legend>Tetto e linea</legend><div class="opz" id="o-spess"></div></fieldset>
    <p class="cfg-scelta"><span id="cfg-testo"></span> <button type="button" id="cfg-copia">Copia</button></p>
  </div>

  <h2>Le prove</h2>
  <h3>Linee normali o più spesse</h3>
  <div class="coppie">
    <div class="coppia"><div class="s"><img src="img/g10/classica-scuro.svg" alt="71 con linee normali"></div><div class="t">71 · linee normali (0,9 dello spessore base)</div></div>
    <div class="coppia"><div class="s"><img src="img/g10/classica-scuro-spesso.svg" alt="71 con linee più spesse"></div><div class="t">71 · linee più spesse (1,4)</div></div>
  </div>
  <h3>Sul biglietto da visita</h3>
  <p class="nota">85 × 55 mm. Davanti il blu, dietro il chiaro. Solo il logo: nomi e contatti quando sono confermati.</p>
  <div class="biglietti">
    <div><div class="bv retro" style="background:#131B2B"><img src="img/g10/classica-scuro.svg" alt="Biglietto, fronte su blu: 71" style="height:auto;width:100%"></div><p class="bvc">71 · fronte</p></div>
    <div><div class="bv fronte"><img src="img/g10/classica-chiaro.svg" alt="Biglietto, retro chiaro: 71"></div><p class="bvc">71 · retro chiaro</p></div>
    <div><div class="bv retro" style="background:#131B2B"><img src="img/g10/rossiccia-scuro.svg" alt="Biglietto, fronte su blu: 73" style="height:auto;width:100%"></div><p class="bvc">73 · fronte</p></div>
  </div>
  <h3>In piccolo</h3>
  <p class="nota">240, 160 e 110 pixel. A 110 la data nel tetto non si legge: per i formati piccolissimi useremo una versione senza data.</p>
  <div class="piccoli" style="background:#131B2B">
    <div class="riga-p" style="border-color:#2A3346"><b style="color:#E0A080">71 · linee normali</b><img src="img/g10/classica-scuro.svg" alt="" style="width:240px"><img src="img/g10/classica-scuro.svg" alt="" style="width:160px"><img src="img/g10/classica-scuro.svg" alt="" style="width:110px"></div>
    <div class="riga-p" style="border-color:#2A3346"><b style="color:#E0A080">71 · linee più spesse</b><img src="img/g10/classica-scuro-spesso.svg" alt="" style="width:240px"><img src="img/g10/classica-scuro-spesso.svg" alt="" style="width:160px"><img src="img/g10/classica-scuro-spesso.svg" alt="" style="width:110px"></div>
  </div>
  <h3>A un colore solo</h3>
  <p class="nota">Per timbri e fotocopie: tutto in blu quasi nero.</p>
  <div class="griglia chiaro"><figure><img src="img/g10/uncolore.svg" alt="Logo a un colore solo"></figure></div>
  <h3>Le misure</h3>
  <details><summary>Mostra la costruzione</summary><img src="img/g10/costruzione.svg" alt="Costruzione del logo con griglia e misure"></details>

  <h2>Cosa ti consiglio</h2>
  <p><strong>71 · Terracotta classica (#C4623B).</strong> È quella che funziona bene <strong>su tutti e due i fondi</strong>: 4,2 : 1 sul blu e 3,5 : 1 sulla carta. È il terracotta «vero», né arancione né rosso, e sul blu scuro scalda senza gridare.</p>
  <p><strong>Seconda scelta: 73 · Terracotta rossiccia (#C95440)</strong>, se lo vuoi più deciso, verso il rosso: anche questa regge su tutti e due i fondi (4,0 e 3,8 : 1).</p>
  <p>Gli <strong>accesi (68, 69)</strong> sul blu sono i più belli e i più luminosi, ma sulla carta si vedono poco (sotto 3 : 1): per la carta servirebbe una seconda tinta più scura. <strong>Linee più spesse:</strong> le consiglio, il colore si vede di più e il logo regge meglio in piccolo.</p>
  <p class="nota">Dimmi il numero e lo spessore, oppure copia la combinazione dallo strumento.</p>
</main>
<footer>
  Bozze di proposta, non ancora approvate. Disegnate in vettoriale. Caratteri: Playfair Display e Raleway, con licenza SIL Open Font License 1.1. Contrasti calcolati con la formula WCAG 2.1. Crediti in <code>docs/CREDITI.md</code>.
</footer>
<script>
{{
const D={dati_js};
const st={{fondo:'quasi',terra:'71',spess:'normale'}};
const SP={{normale:'Normali',spesso:'Più spesse'}};
const cache={{}};
const vista=document.getElementById('cfg-vista'),testo=document.getElementById('cfg-testo');
function bottoni(id,voci,chiave){{
  const box=document.getElementById(id);
  box.innerHTML=voci.map(([k,nome,col])=>`<button type="button" data-k="${{k}}" aria-pressed="${{st[chiave]===k}}">${{col?`<i style="background:${{col}}"></i>`:''}}${{nome}}</button>`).join('');
  box.addEventListener('click',e=>{{const b=e.target.closest('button');if(!b)return;st[chiave]=b.dataset.k;
    box.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));aggiorna()}});
}}
async function aggiorna(){{
  const [f,t,nomeF]=D.fondi[st.fondo];const ter=D.terre.find(x=>String(x[0])===st.terra);
  vista.style.setProperty('--t',t);vista.style.setProperty('--a',ter[2]);vista.style.setProperty('--f',f);
  testo.textContent=`Fondo: ${{nomeF}} · Terracotta: ${{ter[0]}} ${{ter[1]}} (${{ter[2]}}) · Tetto e linea: ${{SP[st.spess]}}`;
  const k=st.spess==='spesso'?'vivo-spesso':'vivo';
  try{{
    if(!cache[k]){{const r=await fetch('img/g10/'+k+'.svg');if(!r.ok)throw 0;cache[k]=await r.text()}}
    vista.innerHTML=cache[k];
  }}catch(e){{vista.textContent='Anteprima non disponibile in questo momento.'}}
}}
bottoni('o-fondo',Object.entries(D.fondi).map(([k,v])=>[k,v[2],v[0]]),'fondo');
bottoni('o-terra',D.terre.map(x=>[String(x[0]),x[0]+' · '+x[1],x[2]]),'terra');
bottoni('o-spess',Object.entries(SP).map(([k,v])=>[k,v]),'spess');
document.getElementById('cfg-copia').addEventListener('click',async e=>{{
  try{{await navigator.clipboard.writeText(testo.textContent);e.target.textContent='Copiato'}}catch(_){{e.target.textContent='Seleziona il testo e copialo'}}
  setTimeout(()=>e.target.textContent='Copia',2000)}});
aggiorna();
}}
</script>
</body>
</html>
'''
open('out10/giro-10.html', 'w').write(head + body)
print('ok')
