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

# ------------------------------------------------------------ testata: menu con le tendine (computer) e pulsante Menu (telefono)
MEGA_IMM = f'''<div class="mega" id="mm-imm" data-lato="imm" hidden><div class="dentro mega-g">
  <form class="cerca" action="immobili.html" role="search" aria-label="Cerca un immobile">
    <p class="mt">Cerca casa <span class="dc">quando apre l'agenzia</span></p>
    <fieldset class="seg"><legend class="sr">Contratto</legend>
      <label><input type="radio" name="contratto" value="vendita" checked><span>In vendita</span></label>
      <label><input type="radio" name="contratto" value="affitto"><span>In affitto</span></label></fieldset>
    <div class="campi">
      <label>Comune<select name="comune"><option>Tutti i comuni</option><option>Lamporecchio</option><option>Altri comuni: da confermare</option></select></label>
      <label>Tipo<select name="tipo"><option>Tutti</option><option>Appartamento</option><option>Casa indipendente</option><option>Rustico o casale</option><option>Villa</option><option>Terreno</option><option>Negozio o ufficio</option></select></label>
      <label>Prezzo fino a<select name="prezzo"><option>Qualsiasi</option><option>150.000 €</option><option>250.000 €</option><option>400.000 €</option></select></label>
      <label>Locali<select name="locali"><option>Tutti</option><option>1</option><option>2</option><option>3</option><option>4 e più</option></select></label>
    </div>
    <button class="btn" type="submit">Vedi gli immobili {I_FRECCIA}</button>
  </form>
  <div class="col">
    <p class="mt">La tua casa</p>
    <ul class="link">
      <li><a href="immobiliare.html#i-vendo">Vendere casa con noi</a></li>
      <li><a href="immobili.html?contratto=affitto">Affittare la tua casa</a></li>
      <li><a href="immobiliare.html#i-compro">Comprare casa: cosa controlliamo</a></li>
      <li><a href="immobiliare.html#scheda">La scheda di controllo</a></li>
    </ul>
  </div>
  <a class="col carta" href="progettazione.html#p-carte"><span class="mt">La differenza</span><span class="tt">Le carte di ogni casa le controllano i geometri dello studio.</span><span class="vai">Vai alla Progettazione {I_FRECCIA}</span></a>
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
    <li><a href="home.html#chi-siamo">Lo studio</a></li>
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
    <li><a href="immobili.html">Immobili in vendita <span class="dc">presto</span></a></li>
    <li><a href="immobili.html?contratto=affitto">Immobili in affitto <span class="dc">presto</span></a></li>
    <li><a href="immobiliare.html#i-vendo">Vendere casa con noi</a></li>
    <li><a href="immobiliare.html#i-compro">Comprare casa</a></li></ul></details>
  <details><summary>Progettazione</summary><ul>
    <li><a href="progettazione.html">La pagina della Progettazione</a></li>
    <li><a href="progettazione.html#p-costruisco">Costruire e ristrutturare</a></li>
    <li><a href="progettazione.html#p-carte">Carte in regola</a></li>
    <li><a href="progettazione.html#fare">Catasto e pratiche</a></li></ul></details>
  <ul class="sciolti"><li><a href="home.html#chi-siamo">Lo studio</a></li><li><a href="home.html#rete">Partner</a></li><li><a href="#contatti">Contatti</a></li></ul>
  <div class="azioni"><a class="btn" href="#contatti">{TEL}Chiama</a><a class="btn-l" href="#contatti">{I_CHAT}WhatsApp</a></div>
</div>'''

# ------------------------------------------------------------ barra in basso sul telefono: due modi da provare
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
    <button type="button" class="btn apri-foglio" aria-expanded="false" aria-controls="foglio">{I_TEL}<span>Contatti</span></button>
  </div>
</div>
<div class="foglio" id="foglio" role="dialog" aria-label="Contatti" hidden>
  <div class="foglio-in">
    <p class="mt">Come preferisci?</p>
    <a class="btn" href="#contatti">{TEL}Chiama lo studio</a>
    <a class="btn-l" href="#contatti">{I_CHAT}Scrivi su WhatsApp</a>
    <a class="btn-l" href="#contatti">Email <span class="dc">indirizzo</span></a>
    <a class="btn-l" href="#contatti">Come arrivare <span class="dc">indirizzo</span></a>
    <button type="button" class="chiudi-foglio btn-t">{I_X}Chiudi</button>
  </div>
</div>'''

def pagina(nome, titolo, qui, corpo, classe=''):
    return f'''<!DOCTYPE html>
<html lang="it" data-riquadri="1" data-barra="a" data-qui="{qui}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0F1E38">
<title>{titolo} — Studio Desideri</title>
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="strade.css">
<link rel="stylesheet" href="sito.css">
</head>
<body class="{classe}">
<a class="vai" href="#corpo">Salta al contenuto</a>
{testata(qui)}
<main id="corpo">
{corpo}
{C.CHIUSURA}
</main>
{barra(qui)}
<script src="sito.js"></script>
</body>
</html>
'''

# ------------------------------------------------------------ HOME
PORTE = f'''<nav class="porte2" aria-label="Le due parti dello studio">
    <a class="porta2" href="immobiliare.html" data-lato="imm">
      <svg class="tetto" viewBox="0 0 120 44" aria-hidden="true"><path d="M3 34 L60 12 L117 34"/><path d="M84 21V8h9v10"/></svg>
      <span class="foto-p" aria-hidden="true"><span class="dc">qui la foto D</span></span>
      <span class="k">01 · L'agenzia</span>
      <span class="t">Immobiliare</span>
      <span class="d">Vendita e affitto, con le carte controllate</span>
      <span class="sotto"><span>Immobili in vendita</span><span>In affitto</span><span>Vendi con noi</span></span>
      <span class="vai">Entra {I_FRECCIA}</span>
    </a>
    <span class="punto" aria-hidden="true">·</span>
    <a class="porta2" href="progettazione.html" data-lato="pro">
      <svg class="tetto" viewBox="0 0 120 44" aria-hidden="true"><path d="M3 34 L60 12 L117 34"/><path d="M84 21V8h9v10"/><path class="q" d="M3 42H117M3 38v8M117 38v8"/></svg>
      <span class="foto-p" aria-hidden="true"><span class="dc">qui la foto C</span></span>
      <span class="k">02 · Lo studio tecnico</span>
      <span class="t">Progettazione</span>
      <span class="d">Progetti, pratiche e Catasto</span>
      <span class="sotto"><span>Costruire e ristrutturare</span><span>Carte in regola</span><span>Catasto</span></span>
      <span class="vai">Entra {I_FRECCIA}</span>
    </a>
  </nav>'''

HOME = f'''<section class="primo" aria-label="Benvenuto">
  <div class="foto">
    <picture><source media="(min-width:56rem)" srcset="img/apertura-orizzontale.webp"><img src="img/apertura-verticale.webp" alt="" width="720" height="1280"></picture>
    <span class="film">Qui finisce il filmato</span>
    <div class="testo"><div class="dentro">
      <p class="et">Dal 1985 · Lamporecchio, Toscana</p>
      <h1 class="tit7">Dal progetto alla casa.</h1>
      <p class="sub">Immobiliare e progettazione, con una rete di partner di fiducia.</p>
    </div></div>
    <a class="scorri" href="#chi-siamo"><span>Scorri giù per sapere chi siamo</span>{I_GIU}</a>
  </div>
  {PORTE}
</section>

<section class="sez" id="chi-siamo"><div class="dentro storia">
  <div>
    <p class="et">Chi siamo</p>
    <h2 class="tit6" style="margin-top:.7rem">Geometri a Lamporecchio dal 1985.</h2>
    <p class="intro" style="margin-top:1rem">Progettiamo case, mettiamo in regola le carte, seguiamo i cantieri. Con l'agenzia dello studio accompagniamo anche chi vende, compra o affitta.</p>
  </div>
  <ol class="anni">
    <li><span class="a">1985</span><span><b>Nasce lo studio</b>Il fondatore apre lo studio di geometri a Lamporecchio. <span class="dc">da confermare</span></span></li>
    <li><span class="a">Oggi</span><span><b>Progetti, pratiche, Catasto</b>Case nuove, ristrutturazioni, carte in regola, cantieri.</span></li>
    <li><span class="a">Presto</span><span><b>Apre l'agenzia dello studio</b>Vendita e affitto, con le carte già controllate dai geometri. <span class="dc">data di apertura</span></span></li>
  </ol>
</div></section>

<section class="sez chiaro" id="cosa"><div class="dentro">
  <p class="et">Cosa facciamo</p>
  <h2 class="tit5" style="margin-top:.6rem">Due parti, un solo studio.</h2>
  <div class="cosa">
    <article data-lato="pro">
      <p class="k">Progettazione</p>
      <h3 class="tit4">Disegniamo la casa nuova e mettiamo in regola quella che c'è.</h3>
      <ul><li>Case nuove e ristrutturazioni</li><li>Pratiche in Comune</li><li>Catasto: planimetrie, accatastamenti, volture</li><li>Carte in regola prima di vendere o comprare</li></ul>
      <a class="btn-l" href="progettazione.html">Vai alla Progettazione {I_FRECCIA}</a>
    </article>
    <article data-lato="imm">
      <p class="k">Immobiliare <span class="dc">quando apre l'agenzia</span></p>
      <h3 class="tit4">Vendere, comprare e affittare casa, con le carte già controllate.</h3>
      <ul><li>Immobili in vendita</li><li>Immobili in affitto</li><li>Vendi o affitta la tua casa con noi</li><li>Ogni casa con la sua scheda di controllo</li></ul>
      <a class="btn-l" href="immobiliare.html">Vai all'Immobiliare {I_FRECCIA}</a>
    </article>
  </div>
</div></section>

<section class="sez" id="differenza"><div class="dentro due-col">
  <div>
    <p class="et">La differenza</p>
    <h2 class="tit5" style="margin-top:.6rem">Prima le carte, poi la casa.</h2>
    <p class="intro" style="margin-top:1rem">Le due parti lavorano insieme. Prima di ogni vendita i geometri dello studio controllano le carte, e scrivono cosa hanno controllato e cosa no.</p>
    <p style="margin-top:1.25rem;display:flex;flex-wrap:wrap;gap:.5rem 1.5rem"><a class="btn-t" href="progettazione.html#p-carte">Come controlliamo le carte</a><a class="btn-t" href="immobiliare.html#scheda">La scheda nelle case in vendita</a></p>
  </div>
  {C.SCHEDA.replace('style="margin-top:1.5rem"', '')}
</div></section>

<section class="sez scuro" id="rete"><div class="dentro">
  <p class="et">La rete</p>
  <h2 class="tit5" style="margin-top:.6rem">Per quello che non facciamo noi, ti presentiamo chi lo fa.</h2>
  <ul class="partner" style="margin-top:1.5rem"><li>Notaio</li><li>Mediatore creditizio</li><li>Perito</li><li>Impresa edile</li><li>Ingegnere</li><li>Impiantista</li><li>Architetto</li></ul>
  <p class="nota-p" style="margin-top:.8rem"><span class="dc">nomi dei partner</span></p>
</div></section>'''

# ------------------------------------------------------------ pagine delle due parti, dai contenuti di «Due strade»
def parte(html, lato):
    h = html.replace(' hidden>', '>', 1)
    h = h.replace('href="#progettazione" data-vai="pro"', 'href="progettazione.html"').replace('href="#immobiliare" data-vai="imm"', 'href="immobiliare.html"')
    return h

def testa_pagina(lato, nome):
    return f'<nav class="briciole dentro" aria-label="Sei qui"><a href="home.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{nome}</span></nav>'

IMM = parte(C.IMM, 'imm').replace('<section class="sez chiaro"><div class="dentro">\n  <p class="et">La differenza</p>', '<section class="sez chiaro" id="scheda"><div class="dentro">\n  <p class="et">La differenza</p>', 1)
IMM = IMM.replace('<p class="nota-p" style="margin-top:1rem"><span class="dc">quando apre l\'agenzia</span> Fino ad allora qui non ci sono annunci.</p>',
                  '<p class="nota-p" style="margin-top:1rem"><span class="dc">quando apre l\'agenzia</span> Fino ad allora qui non ci sono annunci.</p>\n  <p style="margin-top:1.25rem;display:flex;flex-wrap:wrap;gap:.75rem"><a class="btn-l" href="immobili.html">Tutti gli immobili in vendita ' + I_FRECCIA + '</a><a class="btn-l" href="immobili.html?contratto=affitto">In affitto ' + I_FRECCIA + '</a></p>', 1)
PRO = parte(C.PRO, 'pro').replace('<section class="sez"><div class="dentro">\n  <p class="et">Quello che facciamo</p>', '<section class="sez" id="fare"><div class="dentro">\n  <p class="et">Quello che facciamo</p>', 1)

# ------------------------------------------------------------ immobili in vendita e in affitto, con i filtri
IMMOBILI = f'''{testa_pagina('imm', 'Immobili')}
<section class="sez testa-imm" data-lato="imm" style="padding-top:1.25rem"><div class="dentro">
  <p class="et">Immobiliare</p>
  <h1 class="tit6" style="margin-top:.6rem">Immobili <span data-contr>in vendita</span></h1>
  <p class="intro" style="margin-top:.8rem">Ogni annuncio ha la sua scheda di controllo: cosa hanno controllato i geometri dello studio, e cosa no.</p>
  <div class="contr seg" role="radiogroup" aria-label="Contratto">
    <label><input type="radio" name="c" value="vendita" checked><span>In vendita</span></label>
    <label><input type="radio" name="c" value="affitto"><span>In affitto</span></label>
  </div>
</div></section>
<div class="filtri-barra dentro"><button type="button" class="btn-l apri-filtri" aria-expanded="false" aria-controls="filtri">{I_FILTRI}Filtri</button><span class="conta">0 immobili</span></div>
<section class="sez elenco-imm" style="padding-top:1rem"><div class="dentro griglia-imm">
  <form class="filtri" id="filtri" aria-label="Filtri">
    <div class="filtri-capo"><p class="mt">Filtri</p><button type="button" class="chiudi-filtri btn-t">{I_X}Chiudi</button></div>
    <label>Comune<select><option>Tutti i comuni</option><option>Lamporecchio</option><option>Altri comuni: da confermare</option></select></label>
    <label>Tipo<select><option>Tutti</option><option>Appartamento</option><option>Casa indipendente</option><option>Rustico o casale</option><option>Villa</option><option>Terreno</option><option>Negozio o ufficio</option></select></label>
    <fieldset><legend><span data-prezzo>Prezzo</span></legend><div class="due-campi">
      <label>da<select data-p="da"></select></label><label>a<select data-p="a"></select></label></div></fieldset>
    <label>Superficie almeno<select><option>Qualsiasi</option><option>50 m²</option><option>80 m²</option><option>120 m²</option><option>200 m²</option></select></label>
    <fieldset><legend>Locali</legend><div class="pill"><label><input type="checkbox"><span>1</span></label><label><input type="checkbox"><span>2</span></label><label><input type="checkbox"><span>3</span></label><label><input type="checkbox"><span>4+</span></label></div></fieldset>
    <fieldset><legend>Altro</legend><div class="pill"><label><input type="checkbox"><span>Giardino</span></label><label><input type="checkbox"><span>Garage</span></label><label><input type="checkbox"><span>Terrazzo</span></label></div></fieldset>
    <label>Classe energetica almeno<select><option>Qualsiasi</option><option>A</option><option>B</option><option>C</option><option>D</option><option>E</option><option>F</option><option>G</option></select></label>
    <label class="spunta"><input type="checkbox"><span>Solo con la scheda di controllo completa</span></label>
    <button class="btn" type="submit">Mostra gli immobili</button>
  </form>
  <div>
    <div class="vuoto"><p class="tit4">Gli annunci arrivano quando apre l'agenzia.</p><p>Nel frattempo, se cerchi casa o vuoi vendere la tua, chiamaci: ti diciamo come possiamo aiutarti. <span class="dc">data di apertura</span></p></div>
    <ul class="case">
      <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
      <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
      <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
    </ul>
  </div>
</div></section>'''

PAGINE = [
    ('home.html', 'Home', '', HOME, 'home'),
    ('immobiliare.html', 'Immobiliare', 'imm', testa_pagina('imm', 'Immobiliare') + IMM, 'parte'),
    ('progettazione.html', 'Progettazione', 'pro', testa_pagina('pro', 'Progettazione') + PRO, 'parte'),
    ('immobili.html', 'Immobili in vendita e in affitto', 'imm', IMMOBILI, 'immobili'),
]
for f, t, q, corpo, cl in PAGINE:
    (QUI / f).write_text(pagina(f, t, q, corpo, cl), encoding='utf-8')
    print('scritto', f)
