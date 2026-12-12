#!/usr/bin/env python3
"""Genera la prova del sito «La home con le due porte» (10 dicembre 2026), dall'idea del cliente:
dopo il filmato, in alto l'ultima immagine con «Scorri giù»; in basso due riquadri, Immobiliare e Progettazione.
Più giù la storia dello studio. Sul computer il menu in alto con le tendine; sul telefono una barra in basso.
Uso: python3 strumenti/genera.py (dalla cartella della proposta). Non va nel sito."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import contenuti as C

QUI = pathlib.Path(__file__).resolve().parent.parent
TEL = C.TEL

def ico(d, cls='i'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

I_CASA = ico('<path d="M3 11.5 12 5.5l9 6"/><path d="M15.5 7.8V5h2v4.1"/><path d="M5.5 10.2V19h13v-8.8"/><path d="M10 19v-5h4v5"/>')
I_SQUADRA = ico('<path d="M4.5 19.5v-15l15 15Z"/><path d="M8.5 15.5V12l3.5 3.5Z"/><path d="M4.5 8h2M4.5 11h1.5M4.5 14h2"/>')
I_TEL = ico('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>')
I_CHAT = ico('<path d="M4.5 19.5 5.6 16A8 8 0 1 1 8.4 18.6Z"/><path d="M9 10.5c.5 2 2 3.6 4.3 4.2"/>')
I_MENU = ico('<path d="M4 7h16M4 12h16M4 17h16"/>')
I_GIU = ico('<path d="m6 9 6 6 6-6"/>', 'giu')
I_FRECCIA = ico('<path d="M5 12h14M13 6l6 6-6 6"/>', 'fr')
I_FILTRI = ico('<path d="M4 7h10M18 7h2M4 17h4M12 17h8"/><circle cx="16" cy="7" r="2"/><circle cx="10" cy="17" r="2"/>')
I_X = ico('<path d="M6 6l12 12M18 6 6 18"/>')

# tipi di immobile: dalle tipologie degli annunci di Lamporecchio su idealista.it (letti il 10 dicembre 2026)
TIPI = [('app','Appartamento'),('terra','Terratetto o villetta a schiera'),('indip','Casa indipendente o villa'),('casale','Casale o rustico'),('terreno','Terreno'),('garage','Garage o magazzino'),('negozio','Negozio o ufficio')]
OPZ_TIPI = '<option value="">Tutti</option>' + ''.join(f'<option value="{k}">{n}</option>' for k, n in TIPI)

# ------------------------------------------------------------ testata: menu con le tendine (computer) e pulsante Menu (telefono)
MEGA_IMM = f'''<div class="mega" id="mm-imm" data-lato="imm" hidden><div class="dentro mega-g">
  <form class="cerca" action="immobili.html" role="search" aria-label="Cerca un immobile">
    <p class="mt">Cerca casa</p>
    <fieldset class="seg"><legend class="sr">Contratto</legend>
      <label><input type="radio" name="contratto" value="vendita" checked><span>In vendita</span></label>
      <label><input type="radio" name="contratto" value="affitto"><span>In affitto</span></label></fieldset>
    <div class="campi">
      <label>Zona<select name="zona" data-zone-menu><option value="">Tutte le zone</option></select></label>
      <label>Tipo<select name="tipo">{OPZ_TIPI}</select></label>
      <label>Prezzo fino a<select name="a"><option value="">Qualsiasi</option><option value="150000">150.000 €</option><option value="200000">200.000 €</option><option value="300000">300.000 €</option><option value="400000">400.000 €</option></select></label>
      <label>Locali almeno<select name="locmin"><option value="">Tutti</option><option value="2">2</option><option value="3">3</option><option value="4">4</option><option value="5">5 e più</option></select></label>
    </div>
    <button class="btn" type="submit">Vedi gli immobili {I_FRECCIA}</button>
  </form>
  <div class="col">
    <p class="mt">La tua casa</p>
    <ul class="link">
      <li><a href="immobiliare.html#i-vendo">Vendere casa con noi</a></li>
      <li><a href="immobiliare.html#i-compro">Comprare casa: cosa controlliamo</a></li>
      <li><a href="immobiliare.html#scheda">La scheda di controllo</a></li>
    </ul>
  </div>
  <a class="col carta" href="progettazione.html#p-carte"><span class="mt">La differenza</span><span class="tt">Se vuoi, la documentazione della casa te la prepara lo studio tecnico.</span><span class="vai">Vai alla Progettazione {I_FRECCIA}</span></a>
</div></div>'''

MEGA_PRO = f'''<div class="mega" id="mm-pro" data-lato="pro" hidden><div class="dentro mega-g">
  <div class="col">
    <p class="mt">Costruire e ristrutturare</p>
    <ul class="link">
      <li><a href="progettazione.html#p-costruisco">Case nuove</a></li>
      <li><a href="progettazione.html#p-costruisco">Ristrutturazioni</a></li>
      <li><a href="progettazione.html#fare">Cantiere e sicurezza <span class="dc">da confermare</span></a></li>
    </ul>
  </div>
  <div class="col">
    <p class="mt">La documentazione della casa</p>
    <ul class="link">
      <li><a href="progettazione.html#p-carte">Documentazione in regola, prima di vendere o comprare</a></li>
      <li><a href="progettazione.html#fare">Catasto: planimetrie, accatastamenti, volture</a></li>
      <li><a href="progettazione.html#fare">Successioni, rilievi, stime <span class="dc">da confermare</span></a></li>
    </ul>
  </div>
  <a class="col carta" href="progettazione.html#p-costruisco"><span class="mt">Come lavoriamo</span><span class="tt">Quattro passi. Il primo è una telefonata.</span><span class="vai">Vedi i passi {I_FRECCIA}</span></a>
</div></div>'''

def testata(qui):
    cur = lambda x: ' aria-current="page"' if x == qui else ''
    return f'''<header class="testata"><div class="dentro">
  <a class="marchio" href="home.html" aria-label="Studio Desideri, home"><img src="logo/logo-per-fondi-chiari.svg" alt="Studio Desideri" width="180" height="80"></a>
  <nav class="menu-pc" aria-label="Menu principale"><ul>
    <li><button type="button" class="voce" data-lato="imm" aria-expanded="false" aria-controls="mm-imm"{cur('imm')}>Immobiliare {I_GIU}</button></li>
    <li><button type="button" class="voce" data-lato="pro" aria-expanded="false" aria-controls="mm-pro"{cur('pro')}>Progettazione {I_GIU}</button></li>
    <li><a href="studio.html">Lo studio</a></li>
    <li><a href="home.html#rete">Partner</a></li>
    <li><a href="#contatti">Contatti</a></li>
  </ul></nav>
  <a class="btn chiama" href="#contatti">{TEL}<span data-chiama>Chiama</span></a>
  <button type="button" class="apri-menu" aria-expanded="false" aria-controls="menu-tel">{I_MENU}<span>Menu</span></button>
</div>
{MEGA_IMM}
{MEGA_PRO}
</header>
<div class="menu-tel" id="menu-tel" hidden>
  <details open><summary>Immobiliare</summary><ul>
    <li><a href="immobiliare.html">La pagina dell'Immobiliare</a></li>
    <li><a href="immobili.html">Immobili in vendita</a></li>
    <li><a href="immobili.html?contratto=affitto">Immobili in affitto</a></li>
    <li><a href="immobiliare.html#i-vendo">Vendere casa con noi</a></li>
    <li><a href="immobiliare.html#i-compro">Comprare casa</a></li></ul></details>
  <details><summary>Progettazione</summary><ul>
    <li><a href="progettazione.html">La pagina della Progettazione</a></li>
    <li><a href="progettazione.html#p-costruisco">Costruire e ristrutturare</a></li>
    <li><a href="progettazione.html#p-carte">Documentazione in regola</a></li>
    <li><a href="progettazione.html#fare">Catasto e pratiche</a></li></ul></details>
  <ul class="sciolti"><li><a href="studio.html">Lo studio</a></li><li><a href="home.html#rete">Partner</a></li><li><a href="#contatti">Contatti</a></li></ul>
  <div class="azioni"><a class="btn" href="#contatti">{TEL}Chiama</a><a class="btn-l" href="#contatti">{I_CHAT}Scrivi su WhatsApp</a></div>
</div>'''

# ------------------------------------------------------------ barra in basso sul telefono
# A: quattro tasti · B: due nomi e «Contatti» · C: l'orologio (scelta del cliente, 10 dicembre 2026):
# al centro il tondo per contattare, che esce sopra e sotto; ai lati, a metà altezza, le capsule come i due cinturini.
I_MAIL = ico('<rect x="3.5" y="5.5" width="17" height="13" rx="2"/><path d="m4 7 8 6 8-6"/>')
I_AVANTI = ico('<path d="m9 6 6 6-6 6"/>', 'av')
def barra(qui):
    cur = lambda x: ' aria-current="page"' if x == qui else ''
    return f'''<div class="barra" role="region" aria-label="Scorciatoie">
  <nav class="b4" aria-label="Scorciatoie">
    <a href="immobiliare.html" data-lato="imm"{cur('imm')}>{I_CASA}<span>Immobiliare</span></a>
    <a href="progettazione.html" data-lato="pro"{cur('pro')}>{I_SQUADRA}<span>Progettazione</span></a>
    <a href="#contatti" class="ch">{I_TEL}<span>Chiama</span></a>
    <a href="#contatti">{I_CHAT}<span>WhatsApp</span></a>
  </nav>
  <div class="b2">
    <nav class="seg2" aria-label="Le due parti dello studio">
      <a href="immobiliare.html" data-lato="imm"{cur('imm')}>Immobiliare</a><a href="progettazione.html" data-lato="pro"{cur('pro')}>Progettazione</a>
    </nav>
    <button type="button" class="btn apri-foglio" aria-haspopup="dialog" aria-expanded="false" aria-controls="foglio">{I_TEL}<span>Contatti</span></button>
  </div>
  <nav class="bc" aria-label="Scorciatoie">
    <a class="cin" href="immobiliare.html" data-lato="imm"{cur('imm')}>{I_CASA}<span>Immobiliare</span></a>
    <button type="button" class="quadrante apri-foglio" aria-haspopup="dialog" aria-expanded="false" aria-controls="foglio" aria-label="Contatta lo studio">{I_TEL}</button>
    <a class="cin" href="progettazione.html" data-lato="pro"{cur('pro')}>{I_SQUADRA}<span>Progettazione</span></a>
  </nav>
</div>
<div class="foglio" id="foglio" hidden>
  <div class="foglio-in" role="dialog" aria-modal="true" aria-labelledby="foglio-t">
    <div class="foglio-testa"><h2 id="foglio-t">Contatta lo studio</h2><button type="button" class="chiudi-foglio">{I_X}Chiudi</button></div>
    <a class="voce prima" href="#contatti"><span class="ic">{I_TEL}</span><span><b>Chiama</b><small>Il numero dello studio <span class="dc">da confermare</span></small></span>{I_AVANTI}</a>
    <a class="voce" href="#contatti"><span class="ic">{I_CHAT}</span><span><b>WhatsApp</b><small>Scrivi un messaggio <span class="dc">numero da confermare</span></small></span>{I_AVANTI}</a>
    <a class="voce" href="#contatti"><span class="ic">{I_MAIL}</span><span><b>Email</b><small>Scrivi allo studio <span class="dc">indirizzo da confermare</span></small></span>{I_AVANTI}</a>
  </div>
</div>'''

def pagina(nome, titolo, qui, corpo, classe='', extra='', testa=''):
    return f'''<!DOCTYPE html>
<html lang="it"{' data-apertura="2"' if nome == 'home.html' else ''} data-riquadri="2" data-barra="c" data-cint="bianco" data-scorri="piccola" data-qui="{qui}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0F1E38">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<title>{titolo} — Studio Desideri</title>
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="strade.css">
<link rel="stylesheet" href="sito.css">{testa}
</head>
<body class="{classe}">
<a class="vai" href="#corpo">Salta al contenuto</a>
{testata(qui)}
<main id="corpo">
{corpo}
{CHIUSURA_HOME if nome == 'home.html' else C.CHIUSURA}
</main>
{barra(qui)}
<script src="case-esempio.js"></script>
<script src="sito.js"></script>{extra}
</body>
</html>
'''

# ------------------------------------------------------------ HOME
def mini(lato):
    """Video piccolo dentro il riquadro: gli stessi video delle pagine Immobiliare e Progettazione.
    Solo sul computer (scelta del cliente, 10 dicembre 2026): sul telefono restano le foto ferme.
    Non si scarica niente finché sito.js non lo fa partire (dopo il filmato d'apertura e solo se il riquadro si vede)."""
    return (f'<video class="mini" muted loop playsinline preload="none" disablepictureinpicture tabindex="-1" aria-hidden="true">'
            f'<source src="video/{lato}-pc.av1.mp4" type=\'video/mp4; codecs="av01.0.05M.08"\'>'
            f'<source src="video/{lato}-pc.mp4" type="video/mp4"></video>')

# La prima schermata è una tavola di progetto (proposta 2 «Il cartiglio», scelta dal cliente il 10 dicembre 2026,
# «falla più figa»): margine bianco, cornice con i segni di centratura e i riferimenti a griglia come nei fogli
# da disegno (ISO 5457), la foto o il filmato dentro la cornice e il cartiglio in basso a destra, contro la cornice (ISO 7200).
# Niente velo sulla foto: le parole stanno sul bianco pieno. Il titolo si legge dal primo istante, anche mentre gira il filmato.
def squadra(colonne=8, righe=4):
    """La cornice del foglio. Solo disegno (aria-hidden). Numeri sui lati lunghi, lettere sui lati corti, senza I e O."""
    num = ''.join(f'<span>{i}</span>' for i in range(1, colonne + 1))
    let = ''.join(f'<span>{c}</span>' for c in 'ABCDEFGHJKLM'[:righe])
    return (f'<div class="sq" aria-hidden="true">'
            f'<span class="zn zn-t">{num}</span><span class="zn zn-b">{num}</span><span class="zn zn-l">{let}</span><span class="zn zn-r">{let}</span>'
            f'<span class="cm cm-t"></span><span class="cm cm-r"></span><span class="cm cm-b"></span><span class="cm cm-l"></span>'
            f'<span class="lf lf-t"></span><span class="lf lf-r"></span><span class="lf lf-b"></span><span class="lf lf-l"></span></div>')

I_WA = ico('<path d="M4.5 19.5 5.6 16A8 8 0 1 1 8.4 18.6Z"/><path d="M9 10.5c.5 2 2 3.6 4.3 4.2"/>')

# il filmato d'apertura parte dentro la foto: sito.js lo crea solo se serve (non per chi ha chiesto meno movimento o il risparmio dati)
TESTA_HOME = '''
<script>/* decide subito se parte il logo, così la pagina finita non si vede per un attimo prima del bianco. Stesse regole di sito.js */
(function(){try{var c=navigator.connection,n=performance.getEntriesByType('navigation')[0],r=n&&n.type==='reload',q=!!document.referrer&&new URL(document.referrer).origin===location.origin;
if(!matchMedia('(prefers-reduced-motion: reduce)').matches&&!(c&&c.saveData)&&!/[?&]film=no/.test(location.search)&&(r||!q))document.documentElement.classList.add('intro-on');}catch(e){}})();</script>'''

# sopra le porte, il segno per scorrere (richiesta del cliente, 10 dicembre notte): porta a «Chi siamo»
SCORRI = f'''<a class="scorri" href="#situazione"><span>Scorri</span>{ico('<path d="m6 9 6 6 6-6"/>')}</a>'''

PORTE = f'''{SCORRI}
  <nav class="porte-n" aria-label="Le due parti dello studio">
    <a class="po" href="immobiliare.html" data-lato="imm"><span class="th"><img src="img/d3-finestra-q.webp" alt="" width="600" height="600" loading="lazy">{mini('imm')}</span><span class="k">01 · Agenzia immobiliare</span><span class="t">Immobiliare {I_FRECCIA}</span><span class="d">Vendita e affitto, con lo studio tecnico accanto</span></a>
    <a class="po" href="progettazione.html" data-lato="pro"><span class="th"><img src="img/c-tavolo-q.webp" alt="" width="600" height="600" loading="lazy">{mini('pro')}</span><span class="k">02 · Studio tecnico</span><span class="t">Progettazione {I_FRECCIA}</span><span class="d">Progetti, pratiche in Comune e Catasto</span></a>
    <p class="mini-n" hidden><button type="button" class="mini-f" aria-label="Ferma i video dei riquadri"><span class="ic" aria-hidden="true"></span></button></p>
  </nav>'''

# Apertura scelta dal cliente il 10 dicembre 2026, sera (prova 2 «Titolo e contatti», con le sue correzioni):
# 1. il logo dello studio si disegna al centro su fondo bianco, poi va al suo posto nella testata;
# 2. il filmato a tutto schermo, senza cornice;
# 3. alla fine la tavola si disegna (cornice e segni), compaiono titolo, sottotitolo e i due tasti sopra la foto,
#    staccati dai bordi; in alto a destra «Rivedi il video».
# Il logo è lo stesso file della testata (logo/logo-per-fondi-chiari.svg): qui ogni pezzo ha un nome, per animarlo.
def logo_intro():
    import re as _re
    svg = (QUI / 'logo' / 'logo-per-fondi-chiari.svg').read_text(encoding='utf-8')
    nomi = iter(['studio', 'nome', 'tetto', 'terra', 'comignolo', 'data', 'riga'])
    svg = _re.sub(r'<(path|polyline) ', lambda m: f'<{m.group(1)} class="l-{next(nomi)}" ', svg)
    # le linee si disegnano a penna: la lunghezza vera di ogni linea (in unità del disegno) va nella CSS.
    # Niente pathLength: alcuni browser del telefono non lo leggono sulle polyline e la linea esce a trattini che lampeggiano.
    def lunga(m):
        pt = [tuple(map(float, x.split(','))) for x in m.group(2).split()]
        l = sum(((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** .5 for a, b in zip(pt, pt[1:]))
        return f'{m.group(1)}style="--l:{l + 2:.1f}" points="{m.group(2)}"'
    svg = _re.sub(r'(<polyline class="l-[a-z]+" )points="([^"]+)"', lunga, svg)
    svg = svg.replace(' role="img" aria-label="Studio Desideri"', ' aria-hidden="true" focusable="false"', 1)
    return svg.strip()

INTRO = f'<div class="intro-logo" id="intro" hidden><div class="il">{logo_intro()}</div></div>'
# movimento delle sezioni (home.css, home.js): la classe «moto» si mette subito, così niente compare e poi sparisce.
# Se home.js non parte entro 3 secondi la classe si toglie e tutto resta visibile.
TESTA_MOTO = '''
<link rel="stylesheet" href="home.css">
<script>(function(){try{if(!matchMedia('(prefers-reduced-motion: reduce)').matches){var h=document.documentElement;h.classList.add('moto');setTimeout(function(){if(!window.__hs)h.classList.remove('moto');},3000);}}catch(e){}})();</script>'''
I_RIVEDI = ico('<path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4.5v4.2h4.2"/>')

# ------------------------------------------------------------ sezioni della home (10 dicembre sera, proposta 2026-12-10-sezioni-home)
# Le tre case vengono da case-esempio.js (finte, con l'etichetta «Esempio»). Lavori, persone e recensioni sono posti vuoti
# in giallo: li riempie il cliente con materiale vero.
TIPI_H = {'app': 'Appartamento', 'terra': 'Terratetto o villetta a schiera', 'indip': 'Casa indipendente o villa', 'casale': 'Casale o rustico'}
def _eur(n): return f'{n:,}'.replace(',', '.') + ' €'
def vetrina(ids=(1, 2, 6)):
    js = (QUI / 'case-esempio.js').read_text(encoding='utf-8')
    out = []
    for m in re.finditer(r"\{id:(\d+),c:'(\w+)',tipo:'(\w+)',zona:'([^']+)',comune:'([^']+)',prezzo:(\d+),mq:(\d+),locali:(\d+),bagni:(\d+).*?scheda:(\d)", js):
        i, c, tipo, zona, comune, prezzo, mq, loc, bag, sch = m.groups()
        if int(i) not in ids: continue
        prezzo, mq, bag = int(prezzo), int(mq), int(bag)
        pr = _eur(prezzo) + (' al mese' if c == 'affitto' else '')
        mqp = f' <span class="mqp">{round(prezzo / mq):,} €/m²</span>'.replace(',', '.') if c == 'vendita' else ''
        dove = comune if zona == comune else f'{zona}, {comune}'
        out.append(f'<li class="casa"><div class="foto"><span class="es">Esempio · non in vendita</span>Qui la foto vera della casa</div><div class="dati">'
                   f'<span class="pr">{pr}{mqp}</span><span class="tp">{TIPI_H[tipo]} · {dove}</span>'
                   f'<span class="nn">{mq} m² · {loc} locali · {bag} {"bagni" if bag > 1 else "bagno"}</span>'
                   f'<span class="nn"><span class="dc">classe energetica e indici APE</span></span>'
                   + ('<span class="bollino"><span class="segno"></span>Con la scheda di controllo</span>' if sch == '1' else '') + '</div></li>')
    return ''.join(out)
VETRINA = vetrina()
LAVORI = ''.join(f'<li class="casa lavoro"><div class="foto">foto vera del lavoro, con il permesso del proprietario</div><div class="dati">'
                 f'<span class="tp"><span class="dc">cosa: {k}</span></span><span class="nn"><span class="dc">comune e anno</span></span>'
                 f'<span class="nn"><span class="dc">prima e dopo, se ci sono le foto</span></span></div></li>'
                 for k in ('es. casa nuova', 'es. ristrutturazione', 'es. documentazione sistemata prima della vendita'))
CHI = '''<ul class="chi">
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Geometra</span><span class="nome"><span class="dc">nome</span></span>Firma i progetti, le pratiche e la scheda di controllo. <span class="dc">numero d'Albo</span></span></li>
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Agente immobiliare</span><span class="nome"><span class="dc">nome</span></span>Ti segue se vendi, compri o affitti. <span class="dc">iscrizione</span></span></li>
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Il fondatore</span>Ha aperto lo studio nel 1985.</span></li>
  </ul>'''

# il titolo del 10 dicembre sera: la struttura è del cliente («geometri dal 1985 a Lamporecchio e poi sotto qualcosa inerente
# all'agenzia e un sottotitolo»); le parole e le alternative sono in proposte/2026-12-10-cartiglio/.
# Sul telefono girato (orizzontale) si usa la foto orizzontale: quella verticale mostrerebbe solo pavimento e divano.
# ------------------------------------------------------------ le 9 sezioni della home (12 dicembre 2026)
# Dalla proposta 2026-12-12-home-che-convince («Vai», scelta del cliente). Rete, Tav. 02 e Tav. 04 rifatte il 12 dicembre
# dalla proposta 2026-12-12-rete-carte-impegni (scelte: A1, B2 con il vantaggio più evidente, C1 = Tav. 04 tolta). Ogni sezione è una «tavola» numerata del
# progetto, come i fogli di un geometra: Tav. 01 … Tav. 09. I dati che mancano sono in giallo (DA-CONFERMARE 117-125).
# Movimento e scorrimento di lato: home.css e home.js (solo nella home).

def svg(d, cls='disegno', vb='0 0 48 48'):
    """Disegno a tratto: ogni linea ha pathLength=1, così home.css la può «tracciare» quando entra nello schermo."""
    d = d.replace('<path ', '<path pathLength="1" ').replace('<rect ', '<rect pathLength="1" ').replace('<circle ', '<circle pathLength="1" ')
    return f'<svg class="{cls}" viewBox="{vb}" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'

def tav(n, nome):
    """L'etichetta in alto a ogni sezione: il numero della tavola e il suo nome."""
    return f'<p class="tv" data-entra><span class="tv-n">Tav. {n:02d}</span><span class="tv-t">{nome}</span></p>'

I_SC_IND = ico('<path d="m15 6-6 6 6 6"/>')
I_SC_AV = ico('<path d="m9 6 6 6-6 6"/>')
def scorre(nome, voci, cls='', pc='griglia'):
    """Sul telefono: una fila da scorrere di lato, con frecce, conteggio e linea di avanzamento.
    Sul computer (pc='griglia') diventa una griglia; con pc='scorre' resta una fila anche lì."""
    return (f'<div class="scorre {cls}" data-scorre data-entra data-pc="{pc}">'
            f'<div class="sc-t" role="region" aria-label="{nome}" tabindex="0"><ul>{voci}</ul></div>'
            f'<div class="sc-c"><button type="button" class="sc-b" data-dir="-1" aria-label="Indietro">{I_SC_IND}</button>'
            f'<span class="sc-n" aria-hidden="true"><b>1</b> / <span>{voci.count("<li")}</span></span>'
            f'<span class="sc-l" aria-hidden="true"><i></i></span>'
            f'<button type="button" class="sc-b" data-dir="1" aria-label="Avanti">{I_SC_AV}</button></div></div>')

SITUAZIONI = [
    ('Vendo casa', 'Non voglio sorprese al rogito.', 'immobiliare.html#i-vendo',
     '<path d="M8 23 24 11l16 12"/><path d="M12 20v18h24V20"/><path d="M20 38v-9h8v9"/><path d="M36 6v10M33 9h6"/>'),
    ('Compro casa', 'Voglio sapere cosa compro.', 'immobili.html',
     '<path d="M8 23 24 11l16 12"/><path d="M12 20v18h24V20"/><circle cx="24" cy="27" r="3.5"/><path d="M24 30.5V35"/>'),
    ('Ho ereditato una casa', 'Non so da dove cominciare.', 'progettazione.html#p-carte',
     '<rect x="11" y="8" width="20" height="28" rx="1"/><path d="M16 15h10M16 20h10M16 25h6"/><path d="m29 30 5 5 7-9"/>'),
    ('Devo sistemare la documentazione', 'Una veranda, il Catasto, una pratica.', 'progettazione.html#p-carte',
     '<path d="M8 40V8l32 32Z"/><path d="M15 33V23l10 10Z"/><path d="M8 16h4M8 22h3M8 28h4"/>'),
    ('Compro all\'asta', 'La perizia del tribunale: e adesso?', '#d-aste',
     '<path d="m21 9 12 12"/><path d="m16 14 12 12"/><path d="m18.5 11.5 7 7"/><path d="M22 20 9 33"/><path d="M8 40h22"/>'),
]
CARTE_SIT = ''.join(
    f'<li data-entra style="--i:{i}"><a class="sit" href="{h}">{svg(d)}<span class="sit-n">0{i + 1}</span>'
    f'<span class="sit-t">{t}</span><span class="sit-d">«{s}»</span><span class="sit-f">{I_FRECCIA}</span></a></li>'
    for i, (t, s, h, d) in enumerate(SITUAZIONI))

PASSI_H = [
    ('Ci chiami o ci scrivi', 'Ti diciamo cosa serve, e cosa no.', '<span class="dc">la prima telefonata è gratis?</span>'),
    ('Guardiamo la documentazione e la casa', 'I documenti in Comune e al Catasto, poi la casa com\'è oggi.', ''),
    ('Ti scriviamo cosa abbiamo trovato', 'Cosa è in regola, cosa no, cosa non abbiamo controllato. Poi ti aggiorniamo', '<span class="dc">ogni quanto?</span>'),
    ('Decidi tu', 'Con tutto scritto davanti, senza fretta. Nessun lavoro parte senza la tua firma.', ''),
]
PASSI_LI = ''.join(f'<li data-entra style="--i:{i}"><span class="ps-n">0{i + 1}</span><span class="ps-t">{t}</span><span class="ps-d">{d} {x}</span></li>'
                   for i, (t, d, x) in enumerate(PASSI_H))

SPUNTA = svg('<path d="M5 12.5 10 17 19 7"/>', 'sp', '0 0 24 24')
TRATTO = svg('<path d="M6 12h12"/>', 'sp', '0 0 24 24')
# La riga sotto i pulsanti principali: le tre promesse più forti, dove la persona decide (proposta 2026-12-12-rete-carte-impegni, C1).
RASS = ('<p class="rass" data-entra>' + ''.join(f'<span>{SPUNTA}{x}</span>' for x in
        ('Preventivo scritto, prima', 'Nessun impegno', 'La scheda è tua')) + '</p>')

# Tav. 02: la prova in 30 secondi (proposta B2, con il vantaggio di venire da noi ben visibile)
PROVA = [
    ('Avete chiuso un balcone o una terrazza?', '<path d="M6 40h36M10 40V16h18v24"/><path d="M28 22h12v18H28M34 22v18"/>'),
    ('Una soffitta, una cantina o un garage sono diventati stanze?', '<path d="M6 40h36M10 40V22L24 10l14 12v18"/><path d="M18 22h12v8H18z"/>'),
    ('Avete spostato o tolto dei muri?', '<rect x="6" y="10" width="36" height="30"/><path d="M20 10v30" stroke-dasharray="3 3"/><path d="M28 10v30"/>'),
    ('Avete fatto lavori senza una pratica in Comune?', '<rect x="12" y="6" width="24" height="34"/><path d="M17 14h14M17 20h14M17 26h8"/><path d="M30 30l4 4 7-9"/>'),
]
PROVA_LI = ''.join(
    f'<li class="pv" data-entra style="--i:{i}">{svg(d, "disegno pv-d")}<p class="pv-q" id="pv{i}">{q}</p>'
    f'<div class="pv-r" role="group" aria-labelledby="pv{i}">'
    + ''.join(f'<button type="button" aria-pressed="false" data-v="{v}">{n}</button>' for v, n in (('s', 'Sì'), ('n', 'No'), ('?', 'Non so')))
    + '</div></li>' for i, (q, d) in enumerate(PROVA))
CROCE = svg('<path d="M7 7l10 10M17 7 7 17"/>', 'sp', '0 0 24 24')
PRIMA = ['Il rogito può slittare finché non è sistemato.', 'Chi compra aspetta, e può ripensarci.', 'Sistemi di corsa, con meno tempo per scegliere.']
DOPO = ['Lo sai prima dell\'annuncio, con il tempo di decidere.', 'Ti scriviamo cosa serve, quanto tempo, quanto costa.',
        'Vendi con la scheda di controllo da mostrare a chi compra.', 'Geometra e agenzia nello stesso studio: non devi mettere d\'accordo nessuno.']
VS = (f'<div class="vs"><div class="vs-a" data-entra><p class="vs-t">Se lo scopri al rogito</p><ul>'
      + ''.join(f'<li>{CROCE}<span>{x}</span></li>' for x in PRIMA)
      + f'</ul></div><div class="vs-b" data-entra style="--i:1"><p class="vs-e">Il nostro vantaggio</p><p class="vs-t">Se lo scopri con noi, prima</p><ul>'
      + ''.join(f'<li>{SPUNTA}<span>{x}</span></li>' for x in DOPO) + '</ul></div></div>')

# La rete: una casa, tante mani (proposta A1). Ogni numero è un pulsante; sotto, chi è e quando ti serve.
MANI = [
    ('1', 'Ingegnere', 'Muri portanti, solai, sicurezza sismica.', 'apri un muro portante, alzi un piano, fai un ampliamento.', 50, 27),
    ('2', 'Impiantista', 'Luce, acqua, gas, riscaldamento.', 'rifai gli impianti o ti servono le certificazioni.', 30, 71),
    ('3', 'Impresa edile', 'Fa i lavori in cantiere.', 'hai il progetto e i permessi, e si comincia.', 87.5, 40),
    ('4', 'Notaio', 'Fa l\'atto: le chiavi passano di mano.', 'compri o vendi. Lo scegli tu; se non ne hai uno, te lo presentiamo.', 67, 77),
    ('5', 'Perito', 'Stima quanto vale la casa per la banca.', 'compri con il mutuo.', 33.5, 42),
    ('6', 'Mediatore creditizio', 'Ti aiuta a trovare il mutuo.', 'compri e chiedi un prestito alla banca.', 10.5, 76),
    ('G', 'Noi, il geometra', 'La documentazione, il progetto, le pratiche. E chi chiamare, e quando.', 'sempre: siamo il primo passo.', 65, 52),
]
CASA_MANI = svg('<path d="M10 176H290"/><path d="M60 176v10h180v-10" stroke-dasharray="4 3"/><path d="M60 176V86M240 176V86M45 94 150 28l105 66"/>'
                '<path d="M60 130h180M150 130v46"/><rect x="84" y="96" width="34" height="22"/><path d="M188 176v-30h26v30"/>'
                '<path class="ac" d="M76 176v-34h62"/><path d="M252 176V62M272 176V62M252 98h20M252 138h20"/><path class="ac" d="M24 152h16M32 144v16"/>',
                'disegno mani-svg', '0 0 300 200')
PUNTI = ''.join(f'<button type="button" class="mp{" g" if k == "G" else ""}" style="left:{x}%;top:{y}%" aria-pressed="{"true" if i == 0 else "false"}" '
                f'aria-label="{n}" data-i="{i}"><span>{k}</span></button>' for i, (k, n, d, q, x, y) in enumerate(MANI))
NOMI = ''.join(f'<li><button type="button" aria-pressed="{"true" if i == 0 else "false"}" data-i="{i}"><b>{k}</b> {n}</button></li>' for i, (k, n, d, q, x, y) in enumerate(MANI))
DATI_MANI = '|'.join('~'.join((n, d, q)) for (k, n, d, q, x, y) in MANI)

IMPEGNI = [
    'La scheda di controllo è tua. La puoi portare a un\'altra agenzia o al notaio.',
    'Il controllo ha il suo prezzo, staccato dalla vendita.',
    'Il preventivo è scritto, prima di cominciare. Le sanzioni del Comune, se ci sono, te le scriviamo a parte.',
    'Nessun lavoro parte senza la tua firma.',
    'Ti aggiorniamo <span class="dc">ogni quanto?</span>',
]
NO = [
    'Non diciamo «è tutto in regola». Scriviamo cosa abbiamo controllato e cosa no.',
    'Chi controlla la casa non è chi la vende.',
]
PATTO_LI = (''.join(f'<li class="si" data-entra style="--i:{i}">{SPUNTA}<span>{t}</span></li>' for i, t in enumerate(IMPEGNI))
            + ''.join(f'<li class="no" data-entra style="--i:{i + len(IMPEGNI)}">{TRATTO}<span>{t}</span></li>' for i, t in enumerate(NO)))

VOCI_G = ''.join(f'<li><figure class="voce-g"><span class="stelle" aria-hidden="true">★★★★★</span>'
                 f'<blockquote><span class="dc">testo vero della recensione, da Google</span></blockquote>'
                 f'<figcaption><span class="dc">nome come appare</span> · <span class="dc">data</span></figcaption></figure></li>'
                 for _ in range(4))

PERSONE = '''<li><figure class="pers"><span class="pf">foto vera, con consenso</span><figcaption><span class="ru">Geometra</span><span class="nm"><span class="dc">nome</span></span><span class="cs">Iscritto all'Albo <span class="dc">numero</span>. Firma i progetti, le pratiche e la scheda di controllo.</span></figcaption></figure></li>
<li><figure class="pers"><span class="pf">foto vera, con consenso</span><figcaption><span class="ru">Agente immobiliare</span><span class="nm"><span class="dc">nome</span></span><span class="cs"><span class="dc">iscrizione</span> Ti segue se vendi, compri o affitti.</span></figcaption></figure></li>
<li><figure class="pers"><span class="pf">foto vera, con consenso</span><figcaption><span class="ru">Il fondatore</span><span class="nm">Dal 1985</span><span class="cs">Ha aperto lo studio di geometri a Lamporecchio.</span></figcaption></figure></li>'''

MESTIERI = ['Notaio', 'Mediatore creditizio', 'Perito', 'Impresa edile', 'Ingegnere', 'Impiantista', 'Architetto']
NASTRO = ''.join(f'<span>{m}</span><i aria-hidden="true"></i>' for m in MESTIERI)

CASE_S = VETRINA

FONTE_BI = 'https://www.bancaditalia.it/pubblicazioni/sondaggio-abitazioni/2026-sondaggio-abitazioni/03/statistiche_SAB_20261118.pdf'
DOMANDE_H = [
    ('Quanto costa? È un prezzo giusto?',
     'Il prezzo te lo diciamo prima, per scritto. Il controllo ha il suo prezzo, staccato dalla vendita. Le sanzioni del Comune, se ci sono, non le decidiamo noi: te le scriviamo a parte. <span class="dc">prezzo del controllo, o come si calcola</span>'),
    ('Ho il rogito tra un mese: faccio in tempo?',
     'Dipende da cosa manca e da chi deve rispondere, il Catasto o il Comune. Chiamaci subito: dopo aver visto la documentazione ti diciamo se i tempi bastano. <span class="dc">tempi di solito: aggiornamento al Catasto, pratica in Comune</span>'),
    ('Catasto o Comune: cosa devo sistemare?',
     'Sono due cose diverse. Il Catasto descrive com\'è fatta la casa. Il Comune dice se quello che c\'è è permesso. A volte va sistemato uno, a volte tutti e due: te lo diciamo dopo aver visto la documentazione.'),
    ('Quanto prende l\'agenzia? Per quanto tempo mi lego?',
     'Lo trovi scritto nell\'incarico, prima di firmare: quanto prende l\'agenzia e per quanto tempo vale. <span class="dc">provvigione e durata dell\'incarico</span>'),
    ('Chi controlla la casa è lo stesso che la vende?',
     'No. La scheda la firma il geometra dello studio, iscritto all\'Albo. E la scheda è tua: la puoi portare a un\'altra agenzia o al notaio. <span class="dc">da confermare con le regole dello studio</span>'),
    ('Seguite anche chi compra all\'asta?',
     'Sì. Prima dell\'offerta leggiamo con te la perizia del tribunale e guardiamo la documentazione della casa. Se si può visitare, la vediamo insieme. Così sai cosa compri e cosa può servire per sistemarla. <span class="dc">cosa fate esattamente nelle aste giudiziarie, e quanto costa</span>'),
    ('In quanto tempo si vende una casa?',
     f'In Italia, per le case vendute tramite agenzia, in media 5,5 mesi, con uno sconto del 7,7% sul prezzo chiesto. Sono medie nazionali del terzo trimestre 2026: a Lamporecchio può essere diverso. '
     f'<a href="{FONTE_BI}">Fonte: Banca d\'Italia, sondaggio sulle abitazioni</a> <span class="dc">i tempi della vostra agenzia, se li avete</span>'),
]
DOMANDE_D = ''.join(f'<details name="domande"{' id="d-aste"' if 'asta?' in q else ''} data-entra style="--i:{i}"><summary><span class="dq-n">0{i + 1}</span><span class="dq-t">{q}</span><span class="dq-s" aria-hidden="true"></span></summary><div class="dq-r"><p>{r}</p></div></details>'
                    for i, (q, r) in enumerate(DOMANDE_H))

SEZIONI_HOME = f'''
<section class="sez hs" id="situazione"><div class="dentro">
  {tav(1, 'Da dove parti')}
  <h2 class="tit6 hs-h" data-righe>Qual è la tua situazione?</h2>
  <ul class="sit-g">{CARTE_SIT}</ul>
  <p class="hs-sotto" data-entra>Non sai quale? <a class="btn-t" href="#contatti">Chiamaci: te lo diciamo noi.</a></p>
</div></section>

<section class="sez scuro hs" id="documentazione"><div class="dentro">
  {tav(2, 'La documentazione e la casa')}
  <h2 class="tit6 hs-h" data-righe>La tua casa è uguale ai suoi documenti?</h2>
  <p class="intro" data-entra>Al rogito la casa deve corrispondere ai documenti del Catasto. Dopo anni di lavori, a volte non è così. Fai la prova: quattro domande, trenta secondi.</p>
  <div class="doc-g">
    <div class="prova" data-prova>
      <ol>{PROVA_LI}</ol>
      <div class="ris" data-ris aria-live="polite"><p class="ris-t">Rispondi alle domande.</p><p class="ris-d">Le risposte restano sul tuo telefono: non le salviamo. È solo un aiuto a capire, non un controllo.</p></div>
    </div>
    <div class="plus">
      <h3 class="tit4" data-entra>Quando lo scopri fa tutta la differenza.</h3>
      {VS}
      <p class="fonte-n" data-entra>Il Notariato consiglia di controllarlo già prima del compromesso. <a href="https://www.notariato.it/wp-content/uploads/Garanzia_Preliminare_Guida_Notariato_QR_agg_marzo2023.pdf">Fonte: guida del Notariato sul preliminare</a></p>
      <p data-entra style="margin-top:1.25rem"><a class="btn" href="#contatti">Fai controllare la documentazione</a></p>
      {RASS}
    </div>
  </div>
</div></section>

<section class="sez chiaro hs" id="come"><div class="dentro">
  {tav(3, 'Come lavoriamo')}
  <h2 class="tit6 hs-h" data-righe>Quattro passi. Il primo è una telefonata.</h2>
  <div class="passi-h" data-linea><span class="ph-l" aria-hidden="true"><i></i></span><ol>{PASSI_LI}</ol></div>
  <p class="nota-p" data-entra><span class="dc">passi da confermare con lo studio</span></p>
</div></section>

<section class="sez hs" id="fatti"><div class="dentro">
  {tav(4, 'Lo dicono i fatti')}
  <div class="fatti-a">
    <h2 class="tit6 hs-h" data-righe>Lo dicono i fatti, non noi.</h2>
    <p class="voto" data-entra><span class="v-n"><span class="dc">voto</span></span><span class="v-d">su 5 su Google, da <span class="dc">quante</span> recensioni</span></p>
  </div>
  <article class="caso" data-entra>
    <div class="confronto" data-confronto>
      <div class="cf cf-a"><span class="cf-e">Prima</span><span class="cf-p">foto vera di prima, con il permesso del proprietario</span></div>
      <div class="cf cf-b"><span class="cf-e">Dopo</span><span class="cf-p">foto vera di dopo</span></div>
      <span class="cf-m" aria-hidden="true"><span></span></span>
      <input type="range" min="0" max="100" value="50" aria-label="Sposta per confrontare prima e dopo">
    </div>
    <div class="caso-t">
      <p class="et">Un caso vero</p>
      <h3 class="tit4">La veranda che non c'era nei documenti</h3>
      <dl>
        <div><dt>Il problema</dt><dd><span class="dc">cosa c'era che non andava</span></dd></div>
        <div><dt>Cosa abbiamo fatto</dt><dd><span class="dc">la pratica, i tempi</span></dd></div>
        <div><dt>Com'è finita</dt><dd><span class="dc">il rogito, con la documentazione a posto</span></dd></div>
      </dl>
      <p class="nota-p"><span class="dc">storia vera, con il permesso del cliente</span></p>
    </div>
  </article>
  <h3 class="tit4 voci-h" data-entra>Le ultime recensioni</h3>
  {scorre('Recensioni da Google', VOCI_G, 'voci-s', 'scorre')}
  <p class="hs-sotto" data-entra><a class="btn-l" href="#contatti">Leggi tutte le recensioni su Google {I_FRECCIA}</a> <span class="dc">link alla scheda Google</span></p>
</div></section>

<section class="sez chiaro hs" id="chi"><div class="dentro">
  {tav(5, 'Chi c\'è')}
  <h2 class="tit6 hs-h" data-righe>Persone con un nome, a Lamporecchio.</h2>
  {scorre('Le persone dello studio', PERSONE, 'pers-s')}
  <ol class="anni" data-entra>
    <li><b>1985</b><span>Apre lo studio di geometri a Lamporecchio.</span></li>
    <li><b><span class="dc">anno</span></b><span>Apre l'agenzia immobiliare.</span></li>
    <li><b>Oggi</b><span>Il geometra e l'agenzia lavorano insieme.</span></li>
  </ol>
  <p class="hs-sotto" data-entra><a class="btn-t" href="studio.html">La storia dello studio</a></p>
</div></section>

<section class="sez scuro hs" id="rete"><div class="dentro rete-g">
  <div>
    {tav(6, 'La rete')}
    <h2 class="tit6 hs-h" data-righe>Una casa, tante mani. Le teniamo insieme noi.</h2>
    <p class="intro" data-entra>Per quello che non facciamo noi, ti presentiamo chi lo fa. Tocca un numero: vedi chi è e quando ti serve.</p>
    <p class="nota-p" data-entra>Puoi sempre scegliere altri: è un consiglio, non un obbligo. <span class="dc">nomi dei partner</span> <span class="dc">compensi per le segnalazioni: se ci sono, si scrive qui</span></p>
  </div>
  <div class="mani" data-mani="{DATI_MANI}" data-entra>
    <div class="mani-d">{CASA_MANI}{PUNTI}</div>
    <div class="mani-s" aria-live="polite"><p class="ms-n">{MANI[0][1]}</p><p class="ms-d">{MANI[0][2]}</p><p class="ms-q"><b>Ti serve quando</b> {MANI[0][3]}</p></div>
    <ul class="mani-l">{NOMI}</ul>
  </div>
</div></section>

<section class="sez hs" id="case"><div class="dentro">
  {tav(7, 'Case dell\'agenzia')}
  <h2 class="tit6 hs-h" data-righe>Sai cosa compri, prima di vederla.</h2>
  <p class="intro" data-entra>Le case con il bollino hanno la scheda di controllo del geometra. <span class="dc">primi annunci veri</span></p>
  {scorre('Case in vendita e in affitto', CASE_S, 'case-s')}
  <p class="hs-sotto" data-entra><a class="btn-l" href="immobili.html?scheda=1">Vedi solo le case con la scheda {I_FRECCIA}</a> <a class="btn-t" href="#contatti">Non la trovi? Te la cerchiamo noi</a></p>
</div></section>

<section class="sez chiaro hs" id="domande"><div class="dentro dom-g">
  <div>
    {tav(8, 'Domande')}
    <h2 class="tit6 hs-h" data-righe>Le domande che ci fanno tutti.</h2>
    <p class="intro" data-entra>Se la tua non c'è, chiedicela. <a class="btn-t" href="#contatti">Scrivici</a></p>
  </div>
  <div class="dom-l">{DOMANDE_D}</div>
</div></section>'''

CHIUSURA_HOME = f'''<section class="sez scuro chiusura hs" id="contatti"><div class="dentro">
  {tav(9, 'Un passo solo')}
  <h2 class="tit6 hs-h" data-righe>Raccontaci la tua casa. Ti diciamo cosa serve.</h2>
  <div class="azioni" data-entra>
    <a class="btn" href="#contatti">{TEL}<span data-chiama>Chiama lo studio</span></a>
    <a class="btn-l" href="#contatti">{I_WA}Scrivi su WhatsApp</a>
  </div>
  {RASS}
  <p class="sotto-btn" style="color:var(--grigio)"><span class="dc">numero di telefono e WhatsApp</span></p>
  <ol class="dopo-h">
    <li data-entra><span class="dh-n">1</span><span>Ti risponde una persona, entro <span class="dc">quanto?</span></span></li>
    <li data-entra style="--i:1"><span class="dh-n">2</span><span>Ti dice cosa serve per cominciare, e cosa no.</span></li>
    <li data-entra style="--i:2"><span class="dh-n">3</span><span>Nessun impegno prima del preventivo scritto.</span></li>
  </ol>
  <p class="lista-c" data-entra>Non sei ancora pronto? <a href="#contatti">La lista dei documenti per vendere casa</a>: da stampare, gratis, senza lasciare l'email. <span class="dc">la lista: la prepariamo insieme</span></p>
</div>
<p class="firma-f" aria-hidden="true" data-entra><span>Studio</span> <span>Desideri</span></p>
</section>
<footer class="pie"><div class="dentro"><span>Studio Desideri · Lamporecchio (PT) <span class="dc">indirizzo, partita IVA, Albo, iscrizione REA dell'agenzia</span></span><span>Privacy · Cookie</span></div></footer>'''

HOME = f'''{INTRO}
<section class="primo-c" aria-label="Benvenuto">
  <div class="tav">
    <div class="tav-in">
      <div class="tav-m" data-film>
        <picture><source media="(min-width:56rem), (orientation:landscape)" srcset="film/fine-orizzontale-v7.webp"><img src="film/fine-verticale-v7.webp" alt="" width="1080" height="1920" fetchpriority="high"></picture>
        <p class="didas"><button type="button" class="ferma" hidden aria-label="Ferma il filmato"><span class="ic" aria-hidden="true"></span></button></p>
      </div>
      <button type="button" class="rivedi" hidden>{I_RIVEDI}<span>Rivedi il video</span></button>
      <div class="cart">
        <div class="cart-t">
          <h1 class="ti"><span>Il geometra che ti segue</span> <span>e l'agenzia che ti affianca.</span></h1>
          <p class="sf">Due servizi insieme, dalla tua parte, a Lamporecchio. Se vuoi vendere, ti aiutiamo a preparare prima la documentazione della casa. Decidi tu cosa ti serve.</p>
        </div>
        <div class="tasti">
          <a class="wa" href="#contatti">{I_WA}<span>Scrivi su WhatsApp</span></a>
          <a class="btn" href="#contatti">{TEL}<span data-chiama>Chiama lo studio</span></a>
        </div>
      </div>
    </div>
    {squadra(8, 6)}
  </div>
  {PORTE}
</section>

{SEZIONI_HOME}'''

# ------------------------------------------------------------ pagine delle due parti, dai contenuti di «Due strade»
def parte(html, lato):
    h = html.replace(' hidden>', '>', 1)
    h = h.replace('href="#progettazione" data-vai="pro"', 'href="progettazione.html"').replace('href="#immobiliare" data-vai="imm"', 'href="immobiliare.html"')
    return h

def testa_pagina(lato, nome):
    return f'<nav class="briciole dentro" aria-label="Sei qui"><a href="home.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{nome}</span></nav>'

IMM = parte(C.IMM, 'imm').replace('<section class="sez chiaro"><div class="dentro">\n  <p class="et">La differenza</p>', '<section class="sez chiaro" id="scheda"><div class="dentro">\n  <p class="et">La differenza</p>', 1)
IMM = IMM.replace('<p class="nota-p" style="margin-top:1rem"><span class="dc">primi annunci veri, con la loro scheda</span></p>',
                  '<p class="nota-p" style="margin-top:1rem"><span class="dc">primi annunci veri, con la loro scheda</span></p>\n  <p style="margin-top:1.25rem;display:flex;flex-wrap:wrap;gap:.75rem"><a class="btn-l" href="immobili.html">Tutti gli immobili in vendita ' + I_FRECCIA + '</a><a class="btn-l" href="immobili.html?contratto=affitto">In affitto ' + I_FRECCIA + '</a></p>', 1)
PRO = parte(C.PRO, 'pro').replace('<section class="sez"><div class="dentro">\n  <p class="et">Quello che facciamo</p>', '<section class="sez" id="fare"><div class="dentro">\n  <p class="et">Quello che facciamo</p>', 1)

# ------------------------------------------------------------ immobili in vendita e in affitto, con i filtri

def pill(nome, voci, tipo='checkbox'):
    return '<div class="pill">' + ''.join(f'<label><input type="{tipo}" name="{nome}" value="{v}"><span>{t}<small data-n></small></span></label>' for v, t in voci) + '</div>'

IMMOBILI = f'''{testa_pagina('imm', 'Immobili')}
<section class="sez testa-imm" data-lato="imm" style="padding-top:1.25rem"><div class="dentro">
  <p class="et">Immobiliare</p>
  <h1 class="tit6" style="margin-top:.6rem">Immobili <span data-contr>in vendita</span></h1>
  <p class="intro" style="margin-top:.8rem">Le case con la scheda di controllo hanno il bollino: dentro c'è cosa hanno controllato i geometri dello studio, e cosa no.</p>
  <div class="contr seg" role="radiogroup" aria-label="Contratto">
    <label><input type="radio" name="c" value="vendita" checked><span>In vendita</span></label>
    <label><input type="radio" name="c" value="affitto"><span>In affitto</span></label>
  </div>
</div></section>
<div class="esempi dentro" role="note"><p><b>Prova:</b> queste case sono d'esempio, finte, per vedere come funzionano i filtri. Al lancio qui ci sono gli annunci veri.</p><button type="button" class="btn-t" data-oggi>Vedi com'è senza case</button></div>
<div class="filtri-barra dentro"><button type="button" class="btn-l apri-filtri" aria-expanded="false" aria-controls="filtri">{I_FILTRI}Filtri<span class="n-filtri" data-attivi></span></button>
  <label class="ordina"><span class="sr">Ordina</span><select id="ordina"><option value="nuovi">Più recenti</option><option value="pu">Prezzo più basso</option><option value="pg">Prezzo più alto</option><option value="mq">Più grandi</option></select></label>
  <span class="conta" aria-live="polite" data-conta></span></div>
<section class="sez elenco-imm" style="padding-top:1rem"><div class="dentro griglia-imm">
  <form class="filtri" id="filtri" aria-label="Filtri">
    <div class="filtri-capo"><p class="mt">Filtri</p><button type="button" class="chiudi-filtri btn-t">{I_X}Chiudi</button></div>
    <fieldset><legend>Zona <small class="leg">solo dove ci sono case</small></legend><div class="pill" data-zone></div></fieldset>
    <fieldset><legend>Tipo</legend>{pill('tipo', TIPI)}</fieldset>
    <fieldset><legend><span data-prezzo>Prezzo</span></legend><div class="due-campi">
      <label>da<select name="da" data-p="da"></select></label><label>a<select name="a" data-p="a"></select></label></div></fieldset>
    <fieldset><legend>Locali</legend>{pill('locali', [('1','1'),('2','2'),('3','3'),('4','4'),('5','5+')])}</fieldset>
    <details class="altri"><summary>Altri filtri <span data-altri></span></summary><div class="altri-in">
      <fieldset><legend>Superficie</legend><div class="due-campi">
        <label>da<select name="mqda"><option value="">Qualsiasi</option><option value="50">50 m²</option><option value="80">80 m²</option><option value="100">100 m²</option><option value="150">150 m²</option><option value="200">200 m²</option></select></label>
        <label>a<select name="mqa"><option value="">Qualsiasi</option><option value="80">80 m²</option><option value="100">100 m²</option><option value="150">150 m²</option><option value="200">200 m²</option><option value="300">300 m²</option></select></label></div></fieldset>
      <fieldset><legend>Bagni</legend>{pill('bagni', [('1','1'),('2','2'),('3','3+')])}</fieldset>
      <fieldset><legend>Stato</legend>{pill('stato', [('nuovo','Nuovo'),('buono','Buono'),('ristr','Da ristrutturare')])}</fieldset>
      <fieldset><legend>Piano</legend>{pill('piano', [('terra','Piano terra'),('mezzo','Intermedio'),('ultimo','Ultimo')])}</fieldset>
      <fieldset><legend>Caratteristiche</legend>{pill('car', [('giardino','Giardino'),('garage','Garage o posto auto'),('terrazzo','Terrazzo o balcone'),('ascensore','Ascensore'),('cantina','Cantina'),('piscina','Piscina'),('arredato','Arredato')])}</fieldset>
      <fieldset><legend>Classe energetica</legend>{pill('classe', [('AB','A–B'),('CD','C–D'),('EG','E–G')])}</fieldset>
      <label class="spunta"><input type="checkbox" name="pianta"><span>Con la planimetria</span></label>
    </div></details>
    <label class="spunta forte"><input type="checkbox" name="scheda"><span>Solo con la scheda di controllo</span></label>
    <div class="filtri-piede"><button type="button" class="btn-t" data-togli>Togli i filtri</button><button class="btn" type="submit" data-mostra>Mostra le case</button></div>
  </form>
  <div class="risultati">
    <div class="zone-su" data-zone-su></div>
    <div class="attivi" data-chip></div>
    <div class="vuoto" data-vuoto hidden><p class="tit4" data-vuoto-t>In questo momento non ci sono case in elenco.</p><p data-vuoto-d>Se cerchi casa o vuoi vendere la tua, chiamaci: ti diciamo come possiamo aiutarti.</p><p class="vuoto-az" data-vuoto-az></p></div>
    <ul class="case" data-case></ul>
    <p class="altre-t mt" data-altre-t hidden>Le altre case</p>
    <ul class="case altre" data-altre></ul>
    <aside class="avvisami" aria-labelledby="avv-t">
      <p class="mt" id="avv-t">Non c'è la casa che cerchi?</p>
      <p class="tit4">Te la cerchiamo noi, e se arriva ti avvisiamo.</p>
      <p class="msg-t">Il messaggio, già scritto con i tuoi filtri. Lo cambi come vuoi prima di mandarlo:</p>
      <blockquote class="msg" data-msg></blockquote>
      <p class="az"><a class="btn" href="#contatti">{I_CHAT}Mandalo su WhatsApp</a><a class="btn-l" href="#contatti">{TEL}Chiama</a> <span class="dc">numero</span></p>
    </aside>
  </div>
</div></section>'''

# ------------------------------------------------------------ video in alto, sotto il titolo (10 dicembre)
# Il video gira in loop dietro al titolo, senza audio. Scene di 3 s con una parola che dice cosa si vede.
# Sul telefono parte la versione verticale ritagliata sul soggetto. Pulsante per fermarlo (WCAG 2.2.2).
# Con «riduci movimento» il video non si carica nemmeno: resta l'immagine ferma.
SCENE_PAROLE = {
    'imm': ['La vista', 'La porta di casa', 'La visita', 'I documenti, controllati', 'Le chiavi'],
    'pro': ['Il progetto', 'Il disegno', 'Il sopralluogo', 'Il rilievo', 'La casa finita'],
}
# Dal 10 dicembre (sera) anche qui niente velo blu: il video gira pulito dentro la cornice della tavola,
# come nella home, e le parole stanno nel cartiglio bianco in basso.
def eroe(lato, testo):
    parole = '|'.join(SCENE_PAROLE[lato])
    return f"""<section class="eroe tav" data-lato="{lato}" data-vid-box data-parole="{parole}">
  <div class="tav-in">
    <div class="eroe-v" aria-hidden="true"><video muted loop playsinline preload="none" disablepictureinpicture>
      <source src="video/{lato}-pc.av1.mp4" type='video/mp4; codecs="av01.0.05M.08"' media="(min-width:48rem)">
      <source src="video/{lato}-pc.mp4" type="video/mp4" media="(min-width:48rem)">
      <source src="video/{lato}-tel.av1.mp4" type='video/mp4; codecs="av01.0.05M.08"'>
      <source src="video/{lato}-tel.mp4" type="video/mp4"></video></div>
    <p class="didas vid-nota"><button type="button" class="ferma vid-btn" data-vid-btn><span class="ic" aria-hidden="true"></span><span class="t sr">Ferma il video</span></button></p>
    <div class="cart cart-p">
      <p class="parola" aria-hidden="true"><span class="n" data-n>01</span><span data-parola>{SCENE_PAROLE[lato][0]}</span></p>
{testo}
    </div>
  </div>
  {squadra(8, 6)}
</section>"""

def con_video(html, lato):
    """Sposta occhiello, titolo e introduzione sopra il video; i due pulsanti A/B restano sotto."""
    m = re.search(r'<section class="sez testa"><div class="dentro">\n(.*?)(  <nav class="stanze")', html, re.S)
    testo = m.group(1).replace('<h2 class="tit6" style="margin-top:.7rem">', '<h1 class="tit6 eroe-h">').replace('</h2>', '</h1>', 1)
    resto = html[:m.start()] + eroe(lato, testo) + '\n<section class="sez testa sotto-eroe"><div class="dentro">\n' + m.group(2) + html[m.end():]
    return resto

STUDIO = testa_pagina('', 'Lo studio') + f'''
<section class="sez" id="storia"><div class="dentro storia">
  <div>
    <p class="et">Lo studio</p>
    <h1 class="tit6" style="margin-top:.7rem">Lo studio, dal 1985 a oggi.</h1>
    <p class="intro" style="margin-top:1rem">Progettiamo case, mettiamo in regola la documentazione, seguiamo i cantieri. Con l'agenzia dello studio accompagniamo anche chi vende, compra o affitta.</p>
  </div>
  <ol class="anni">
    <li><span class="a">1985</span><span><b>Nasce lo studio</b>Il fondatore apre lo studio di geometri a Lamporecchio. Da allora lo studio segue anche la parte tecnica delle compravendite: documentazione, Catasto, planimetrie. <span class="dc">da confermare con il fondatore: cosa seguiva nelle compravendite</span></span></li>
    <li><span class="a">Oggi</span><span><b>Studio tecnico e agenzia immobiliare</b>Case nuove, ristrutturazioni, documentazione in regola, cantieri. E vendita e affitto con l'agenzia dello studio. <span class="dc">anno di apertura dell'agenzia</span></span></li>
  </ol>
</div></section>
<section class="sez chiaro"><div class="dentro">
  <p class="et">Chi c'è</p>
  <h2 class="tit5" style="margin-top:.6rem">Le persone che ti seguono.</h2>
  {CHI}
  <p style="margin-top:1.5rem;display:flex;flex-wrap:wrap;gap:.75rem 1.5rem;align-items:center"><a class="btn-l" href="progettazione.html">Progettazione {I_FRECCIA}</a><a class="btn-l" href="immobiliare.html">Immobiliare {I_FRECCIA}</a><a class="btn-t" href="home.html#rete">I partner dello studio</a></p>
</div></section>'''

PAGINE = [
    ('home.html', 'Geometra e agenzia immobiliare a Lamporecchio', '', HOME, 'home', '\n<script src="home.js"></script>', TESTA_HOME + TESTA_MOTO),
    ('immobiliare.html', 'Immobiliare', 'imm', testa_pagina('imm', 'Immobiliare') + con_video(IMM, 'imm'), 'parte'),
    ('progettazione.html', 'Progettazione', 'pro', testa_pagina('pro', 'Progettazione') + con_video(PRO, 'pro'), 'parte'),
    ('studio.html', 'Lo studio', '', STUDIO, 'studio'),
    ('immobili.html', 'Immobili in vendita e in affitto', 'imm', IMMOBILI, 'immobili', '<script src="immobili.js"></script>'),
]
for f, t, q, corpo, cl, *x in PAGINE:
    (QUI / f).write_text(pagina(f, t, q, corpo, cl, *x), encoding='utf-8')
    print('scritto', f)

# ------------------------------------------------------------ prove dell'apertura (10 dicembre sera)
# Il cliente ha scelto la prova 2, con correzioni: ora è la home. Le tre pagine di prova restano solo come rimando,
# perché la proposta 2026-12-10-apertura-prove ci punta.
for n in '123':
    (QUI / f'prova-{n}.html').write_text('<!DOCTYPE html>\n<html lang="it"><head><meta charset="utf-8"><meta name="robots" content="noindex">'
        '<meta http-equiv="refresh" content="0; url=home.html"><title>Studio Desideri</title></head>'
        '<body><p><a href="home.html">La prova scelta ora è la home</a></p></body></html>\n', encoding='utf-8')
    print('scritto', f'prova-{n}.html (rimando)')
