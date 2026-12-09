# Pagina dell'undicesimo giro: sei dettagli ben diversi sui tre fondi scuri, riga «GEOMETRI · REAL ESTATE · PARTNER».
import json, re
m = open('modello9.html').read()
head = m[:m.index('<body>')]
head = head.replace('<title>Studio Desideri · logo, i colori della ricerca</title>', '<title>Studio Desideri · logo, tre fondi e sei colori</title>')
head = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Logo di uno studio di geometri, immobiliare e rete di partner su tre fondi scuri (blu, marrone, verde) con sei colori ben diversi per tetto e linea, contrasti, prove su biglietto e in piccolo, e uno strumento per provare fondo, colore e spessore.">', head)
head = head.replace('</style>', """.scala{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.5rem;margin:1rem 0}
.scala div div{aspect-ratio:2;border-radius:.4rem;border:1px solid var(--riga)}
.scala p{margin:.2rem 0 0;font-size:.75rem;text-align:center;line-height:1.2}
.carte{display:grid;gap:1rem}
.carta-l{border:1px solid var(--riga);background:#fff}
.carta-l .s{padding:1rem}
.carta-l img{width:100%;height:auto;display:block}
.carta-l .t{padding:.75rem 1rem;font-size:.9375rem}
.carta-l .t b{display:block;font-size:1.0625rem}
.carta-l .t i{display:inline-block;width:1rem;height:1rem;border-radius:50%;vertical-align:-2px;margin-right:.35rem;border:1px solid #0002}
.carta-l.cons{outline:2px solid var(--mattone)}
.carta-l .g9{display:inline-block;font-size:.75rem;font-weight:700;letter-spacing:.05em;background:var(--carta);border:1px solid var(--riga);padding:.05rem .4rem;margin-left:.3rem}
.cfg-vista{min-height:10rem}
@media (min-width:52rem){.carte{grid-template-columns:1fr 1fr}}
</style>""")
D = json.load(open('out11/dati.json'))
L = D['loghi']
CONS, SEC, TERZA = 81, 80, 92
FAM = [('blu', 'Fondo blu', 'Blu notte #1D2A3F'), ('marrone', 'Fondo marrone', 'Caffè #3B2A22'), ('verde', 'Fondo verde', 'Verde bosco #1F3A2E')]
num = lambda x: f'{x:.1f}'.replace('.', ',')
scala = ''.join(f'<div><div style="background:{c}"></div><p>{n}</p></div>' for k, n, c in D['dettagli'])
def carta(l):
    extra = ' · consigliato' if l['n'] == CONS else (' · seconda scelta' if l['n'] == SEC else (' · se preferisci il verde' if l['n'] == TERZA else ''))
    g9 = '<span class="g9">come nel giro 9</span>' if l['giro9'] else ''
    return (f'<article class="carta-l{" cons" if l["n"] == CONS else ""}" id="l{l["n"]}">'
            f'<div class="s" style="background:{l["fondo"]}"><img src="img/g11/{l["fam"]}-{l["k"]}.svg" alt="Logo {l["n"]}: {l["nome"]} su {l["fam"]}" loading="lazy"></div>'
            f'<div class="t"><b><i style="background:{l["col"]}"></i>{l["n"]} · {l["nome"]}{extra}{g9}</b>'
            f'{l["col"]} · contrasto sul fondo {num(l["contrasto"])} : 1</div></article>')
sezioni = ''
for fk, titolo, sotto in FAM:
    sezioni += f'<h2>{titolo}</h2><p class="nota">{sotto} · scritte crema, contrasto {num(D["testo"][fk])} : 1</p><div class="carte">'
    sezioni += ''.join(carta(l) for l in L if l['fam'] == fk) + '</div>'
pe = D['peggio']; dmin = D['dmin']
nomi_f = {'blu': 'Blu', 'marrone': 'Marrone', 'verde': 'Verde'}
dati_js = json.dumps({'fondi': {k: [v[0], nomi_f[v[2]] + ' · ' + v[1]] for k, v in D['fondi'].items()},
                      'dett': [[k, n, c] for k, n, c in D['dettagli']]}, ensure_ascii=False)
body = f'''<body>
<header>
  <p class="m">Logo · tre fondi e sei colori · 9 dicembre 2026</p>
  <h1>Blu, marrone o verde</h1>
  <p>Impostazione che hai scelto dal giro 9: <strong>tetto col comignolo, DESIDERI maiuscolo, data nel tetto, «GEOMETRI · REAL ESTATE · PARTNER»</strong>, nessuna frase, scritte crema su fondo scuro.</p>
  <p>Avevi ragione: i dieci terracotta del giro 10 erano troppo simili. Ho misurato la differenza tra due colori vicini con la formula CIEDE2000: nel giro 10 era tra 3 e 4,5 punti. Qui i sei colori per tetto e linea distano tra loro <strong>almeno {num(dmin[0])} punti</strong>.</p>
  <div class="scala">{scala}</div>
  <p class="nota">Ogni fondo ha tutti e sei i colori (78–95). Il primo di ogni fondo è quello che avevi visto nel giro 9. Tutti i colori superano 3 : 1 su tutti i fondi (il più basso è l'arancio cotto sul noce, {num(pe[0])} : 1).</p>
</header>
<main>
  {sezioni}

  <h2>Prova tu</h2>
  <p>Ogni fondo ha anche due tonalità in più (per esempio blu navy e blu quasi nero). Scegli fondo, colore e spessore di tetto e linea.</p>
  <div class="cfg">
    <div id="cfg-vista" class="cfg-vista" aria-live="polite"></div>
    <fieldset><legend>Fondo</legend><div class="opz" id="o-fondo"></div></fieldset>
    <fieldset><legend>Tetto e linea</legend><div class="opz" id="o-dett"></div></fieldset>
    <fieldset><legend>Spessore</legend><div class="opz" id="o-spess"></div></fieldset>
    <p class="cfg-scelta"><span id="cfg-testo"></span> <button type="button" id="cfg-copia">Copia</button></p>
  </div>

  <h2>Le prove</h2>
  <h3>Linee normali o più spesse</h3>
  <div class="carte">
    <div class="carta-l"><div class="s" style="background:#1D2A3F"><img src="img/g11/blu-arancio.svg" alt="81 con linee normali"></div><div class="t">81 · linee normali</div></div>
    <div class="carta-l"><div class="s" style="background:#1D2A3F"><img src="img/g11/blu-arancio-spesso.svg" alt="81 con linee più spesse"></div><div class="t">81 · linee più spesse (1,4 volte)</div></div>
  </div>
  <h3>Sul biglietto da visita</h3>
  <p class="nota">85 × 55 mm, solo il logo: nomi e contatti quando sono confermati.</p>
  <div class="biglietti">
    <div><div class="bv retro" style="background:#1D2A3F"><img src="img/g11/blu-arancio-spesso.svg" alt="Biglietto 81" style="height:auto;width:100%"></div><p class="bvc">81 · blu e arancio cotto</p></div>
    <div><div class="bv retro" style="background:#1D2A3F"><img src="img/g11/blu-oro-spesso.svg" alt="Biglietto 80" style="height:auto;width:100%"></div><p class="bvc">80 · blu e oro sabbia</p></div>
    <div><div class="bv retro" style="background:#1F3A2E"><img src="img/g11/verde-oro-spesso.svg" alt="Biglietto 92" style="height:auto;width:100%"></div><p class="bvc">92 · verde e oro sabbia</p></div>
    <div><div class="bv retro" style="background:#3B2A22"><img src="img/g11/marrone-oro-spesso.svg" alt="Biglietto 87" style="height:auto;width:100%"></div><p class="bvc">87 · marrone e oro sabbia</p></div>
  </div>
  <h3>In piccolo</h3>
  <p class="nota">240, 160 e 110 pixel, linee più spesse. A 110 la data nel tetto non si legge: per i formati piccolissimi useremo una versione senza data.</p>
  <div class="piccoli" style="background:#1D2A3F">
    <div class="riga-p" style="border-color:#33405A"><b style="color:#E07A45">81</b><img src="img/g11/blu-arancio-spesso.svg" alt="" style="width:240px"><img src="img/g11/blu-arancio-spesso.svg" alt="" style="width:160px"><img src="img/g11/blu-arancio-spesso.svg" alt="" style="width:110px"></div>
    <div class="riga-p" style="border-color:#33405A"><b style="color:#D9B26F">80</b><img src="img/g11/blu-oro-spesso.svg" alt="" style="width:240px"><img src="img/g11/blu-oro-spesso.svg" alt="" style="width:160px"><img src="img/g11/blu-oro-spesso.svg" alt="" style="width:110px"></div>
  </div>
  <h3>E sulla carta bianca?</h3>
  <p>Questi sei colori sono chiari: sono fatti per stare sul fondo scuro. Su carta bianca (documenti, carta intestata) si vedrebbero poco. Quando scegli, preparo la <strong>versione per la carta</strong>: scritte nel colore del fondo e tetto in una tinta più scura dello stesso colore.</p>

  <h2>Cosa ti consiglio</h2>
  <p><strong>81 · Blu notte e arancio cotto, con le linee più spesse.</strong> È quello che avevi chiesto nel giro 10 (blu scuro e terracotta), ma stavolta il tetto si vede davvero: arancio e blu sono colori opposti, quindi il tetto risalta. Nella ricerca del giro 9 il blu era tra i colori legati alla «competenza» (Labrecque e Milne, 2012).</p>
  <p><strong>Seconda scelta: 80 · Blu notte e oro sabbia.</strong> Più calmo ed elegante dell'arancio. Ricorda un po' il sabbia che ti piaceva, ma sul blu non fa «pacchetto di sigarette».</p>
  <p><strong>Se preferisci il verde: 92 · Verde bosco e oro sabbia.</strong> Il marrone con l'arancio (84) è bello ma è tutto caldo: il tetto si stacca meno dal fondo. <strong>Tutto crema</strong> (83, 89, 95) è la versione più sobria e costa meno in stampa, perché usa un colore solo sul fondo.</p>
  <p class="nota">È il mio parere. Dimmi il numero e lo spessore, oppure copia la combinazione dallo strumento.</p>
</main>
<footer>
  Bozze di proposta, non ancora approvate. Disegnate in vettoriale. Caratteri: Playfair Display e Raleway, con licenza SIL Open Font License 1.1. Contrasti con la formula WCAG 2.1; differenza tra colori con la formula CIEDE2000 (Sharma, Wu e Dalal, 2005). Crediti in <code>docs/CREDITI.md</code>.
</footer>
<script>
{{
const D={dati_js};
const st={{fondo:'blu',dett:'arancio',spess:'spesso'}};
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
  const [f,nomeF]=D.fondi[st.fondo];const d=D.dett.find(x=>x[0]===st.dett);
  vista.style.setProperty('--t','#F3EEE4');vista.style.setProperty('--a',d[2]);vista.style.setProperty('--f',f);
  testo.textContent=`Fondo: ${{nomeF}} (${{f}}) · Tetto e linea: ${{d[1]}} (${{d[2]}}) · Spessore: ${{SP[st.spess]}}`;
  const k=st.spess==='spesso'?'vivo-spesso':'vivo';
  try{{
    if(!cache[k]){{const r=await fetch('img/g11/'+k+'.svg');if(!r.ok)throw 0;cache[k]=await r.text()}}
    vista.innerHTML=cache[k];
  }}catch(e){{vista.textContent='Anteprima non disponibile in questo momento.'}}
}}
bottoni('o-fondo',Object.entries(D.fondi).map(([k,v])=>[k,v[1],v[0]]),'fondo');
bottoni('o-dett',D.dett,'dett');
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
open('out11/giro-11.html', 'w').write(head + body)
print('ok')
