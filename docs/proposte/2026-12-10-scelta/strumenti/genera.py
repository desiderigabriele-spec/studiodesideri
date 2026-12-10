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
  <a class="col carta" href="progettazione.html#p-carte"><span class="mt">La differenza</span><span class="tt">Se vuoi, le carte della casa te le prepara lo studio tecnico.</span><span class="vai">Vai alla Progettazione {I_FRECCIA}</span></a>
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
    <p class="mt">Le carte della casa</p>
    <ul class="link">
      <li><a href="progettazione.html#p-carte">Carte in regola, prima di vendere o comprare</a></li>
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
    <li><a href="progettazione.html#p-carte">Carte in regola</a></li>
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
{C.CHIUSURA}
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
SCORRI = f'''<a class="scorri" href="#carte"><span>Scorri</span>{ico('<path d="m6 9 6 6 6-6"/>')}</a>'''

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
                 for k in ('es. casa nuova', 'es. ristrutturazione', 'es. carte sistemate prima della vendita'))
CHI = '''<ul class="chi">
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Geometra</span><span class="nome"><span class="dc">nome</span></span>Firma i progetti, le pratiche e la scheda di controllo. <span class="dc">numero d'Albo</span></span></li>
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Agente immobiliare</span><span class="nome"><span class="dc">nome</span></span>Ti segue se vendi, compri o affitti. <span class="dc">iscrizione</span></span></li>
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Il fondatore</span>Ha aperto lo studio nel 1985.</span></li>
  </ul>'''

# il titolo del 10 dicembre sera: la struttura è del cliente («geometri dal 1985 a Lamporecchio e poi sotto qualcosa inerente
# all'agenzia e un sottotitolo»); le parole e le alternative sono in proposte/2026-12-10-cartiglio/.
# Sul telefono girato (orizzontale) si usa la foto orizzontale: quella verticale mostrerebbe solo pavimento e divano.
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
          <p class="sf">Due servizi insieme, dalla tua parte, a Lamporecchio. Se vuoi vendere, ti aiutiamo a preparare prima le carte della casa. Decidi tu cosa ti serve.</p>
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

<section class="sez" id="carte"><div class="dentro due-col">
  <div>
    <p class="et">Le carte della casa</p>
    <h2 class="tit5" style="margin-top:.6rem">Le carte della casa, se le vuoi.</h2>
    <p class="intro" style="margin-top:1rem">Se vendi, i geometri dello studio possono controllare le carte della casa prima dell'annuncio, e scrivere cosa hanno controllato e cosa no. Lo decidi tu.</p>
    {C.REGOLE}
    <p style="margin-top:1.5rem;display:flex;flex-wrap:wrap;gap:.75rem 1.5rem;align-items:center"><a class="btn" href="#contatti">Chiedi il controllo della tua casa</a><a class="btn-t" href="immobiliare.html#scheda">Come funziona la scheda</a></p>
  </div>
  {C.SCHEDA.replace('style="margin-top:1.5rem"', '')}
</div></section>

<section class="sez chiaro" id="case"><div class="dentro">
  <p class="et">Case dell'agenzia</p>
  <h2 class="tit5" style="margin-top:.6rem">Case in vendita e in affitto.</h2>
  <p class="nota-p" style="margin-top:.8rem"><span class="dc">primi annunci veri, con foto e classe energetica</span></p>
  <ul class="case">{VETRINA}</ul>
  <p style="margin-top:1.5rem;display:flex;flex-wrap:wrap;gap:.75rem 1.5rem;align-items:center"><a class="btn-l" href="immobili.html">Vedi tutte le case {I_FRECCIA}</a><a class="btn-t" href="#contatti">Non la trovi? Te la cerchiamo noi</a></p>
</div></section>

<section class="sez" id="lavori"><div class="dentro">
  <p class="et">Lavori dello studio</p>
  <h2 class="tit5" style="margin-top:.6rem">Cosa abbiamo fatto, e dove.</h2>
  <p class="intro" style="margin-top:1rem">Case nuove, ristrutturazioni, carte sistemate. Ogni lavoro con il suo comune.</p>
  <ul class="case">{LAVORI}</ul>
  <p style="margin-top:1.25rem">Lavoriamo a Lamporecchio e dintorni. <span class="dc">elenco dei comuni dove lavora lo studio</span></p>
  <p style="margin-top:1rem"><a class="btn-l" href="progettazione.html">Vai alla Progettazione {I_FRECCIA}</a></p>
</div></section>

<section class="sez chiaro" id="chi"><div class="dentro">
  <p class="et">Chi c'è</p>
  <h2 class="tit5" style="margin-top:.6rem">Le persone che ti seguono.</h2>
  {CHI}
  <p style="margin-top:1.25rem">Lo studio di geometri c'è dal 1985. L'agenzia immobiliare dello studio è nata dopo. <span class="dc">anno di apertura dell'agenzia</span></p>
  <p style="margin-top:.6rem"><a class="btn-t" href="studio.html">La storia dello studio</a></p>
</div></section>

<section class="sez" id="clienti"><div class="dentro">
  <p class="et">Cosa dicono i clienti</p>
  <h2 class="tit5" style="margin-top:.6rem">Le recensioni, da Google.</h2>
  <ul class="voci">
    <li><span class="dc">recensione vera da Google: testo, nome come appare, data</span></li>
    <li><span class="dc">recensione vera da Google: testo, nome come appare, data</span></li>
    <li><span class="dc">recensione vera da Google: testo, nome come appare, data</span></li>
  </ul>
  <p class="nota-p" style="margin-top:1rem"><span class="dc">link alla scheda Google dello studio</span> <span class="dc">quali mostrare: consiglio le più recenti, non solo le migliori</span></p>
</div></section>

<section class="sez scuro" id="rete"><div class="dentro">
  <p class="et">La rete</p>
  <h2 class="tit5" style="margin-top:.6rem">Per quello che non facciamo noi, ti presentiamo chi lo fa.</h2>
  <ul class="partner" style="margin-top:1.5rem"><li>Notaio</li><li>Mediatore creditizio</li><li>Perito</li><li>Impresa edile</li><li>Ingegnere</li><li>Impiantista</li><li>Architetto</li></ul>
  <p class="nota-p" style="margin-top:.8rem"><span class="dc">nomi dei partner</span></p>
</div></section>

<section class="sez chiaro" id="domande"><div class="dentro">
  <p class="et">Domande</p>
  <h2 class="tit5" style="margin-top:.6rem">Quanto tempo, quanto costa.</h2>
  <div class="domande">
    <details><summary>Quanto costa il controllo delle carte?</summary><p>Ha il suo prezzo, staccato dalla vendita. Dipende dalla casa: te lo diciamo prima di cominciare. <span class="dc">prezzo, o come si calcola</span></p></details>
    <details><summary>Quanto tempo serve per mettere in regola una casa?</summary><p>Dipende da cosa manca. Dopo il controllo ti scriviamo cosa serve, quanto tempo ci vuole e quanto costa. <span class="dc">tempi di solito: pratica in Comune, aggiornamento al Catasto</span></p></details>
    <details><summary>Quanto prende l'agenzia se vendo?</summary><p>Te lo diciamo al primo incontro, e lo trovi scritto nell'incarico, prima di cominciare. <span class="dc">provvigione: percentuale o come si calcola</span></p></details>
    <details><summary>Per il controllo devo vendere con voi?</summary><p>No. La scheda è tua: la puoi portare a un'altra agenzia o al tuo notaio. <span class="dc">da confermare con le regole dello studio</span></p></details>
  </div>
</div></section>'''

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
    'imm': ['La vista', 'La porta di casa', 'La visita', 'Le carte, controllate', 'Le chiavi'],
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
    <p class="intro" style="margin-top:1rem">Progettiamo case, mettiamo in regola le carte, seguiamo i cantieri. Con l'agenzia dello studio accompagniamo anche chi vende, compra o affitta.</p>
  </div>
  <ol class="anni">
    <li><span class="a">1985</span><span><b>Nasce lo studio</b>Il fondatore apre lo studio di geometri a Lamporecchio. Da allora lo studio segue anche la parte tecnica delle compravendite: carte, Catasto, planimetrie. <span class="dc">da confermare con il fondatore: cosa seguiva nelle compravendite</span></span></li>
    <li><span class="a">Oggi</span><span><b>Studio tecnico e agenzia immobiliare</b>Case nuove, ristrutturazioni, carte in regola, cantieri. E vendita e affitto con l'agenzia dello studio. <span class="dc">anno di apertura dell'agenzia</span></span></li>
  </ol>
</div></section>
<section class="sez chiaro"><div class="dentro">
  <p class="et">Chi c'è</p>
  <h2 class="tit5" style="margin-top:.6rem">Le persone che ti seguono.</h2>
  {CHI}
  <p style="margin-top:1.5rem;display:flex;flex-wrap:wrap;gap:.75rem 1.5rem;align-items:center"><a class="btn-l" href="progettazione.html">Progettazione {I_FRECCIA}</a><a class="btn-l" href="immobiliare.html">Immobiliare {I_FRECCIA}</a><a class="btn-t" href="home.html#rete">I partner dello studio</a></p>
</div></section>'''

PAGINE = [
    ('home.html', 'Geometra e agenzia immobiliare a Lamporecchio', '', HOME, 'home', '', TESTA_HOME),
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
