#!/usr/bin/env python3
"""Genera le tre varianti di «Due strade» dalla stessa base.
Le parti comuni (testata, apertura, porte, le due parti, chiusura) sono scritte una volta sola qui sotto;
ogni variante aggiunge il suo stile, la sua scelta nell'apertura e il suo pulsante per cambiare parte.
Uso: python3 strumenti/genera.py (dalla cartella della proposta). Non va nel sito."""
import pathlib

QUI = pathlib.Path(__file__).resolve().parent.parent

TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z" stroke-linejoin="round"/></svg>'

SCHEDA = '''<article class="scheda" style="margin-top:1.5rem">
      <header><span>Scheda di controllo</span><span class="dc">esempio · voci da confermare</span></header>
      <div class="gr ok"><h4><span class="segno"></span>Controllato</h4><ul>
        <li>La planimetria del Catasto, confrontata con la casa</li>
        <li>I permessi trovati in Comune</li>
        <li>Proprietari e dati del Catasto</li></ul></div>
      <div class="gr da"><h4><span class="segno"></span>Da sistemare</h4><ul>
        <li>Veranda chiusa senza permesso<small>Cosa serve, quanto tempo, quanto costa: scritto qui.</small></li></ul></div>
      <div class="gr no"><h4><span class="segno"></span>Non controllato</h4><ul>
        <li>Impianti<small>Li controlla un impiantista: te lo presentiamo noi.</small></li><li>Strutture e fondazioni<small>Le controlla un ingegnere: te lo presentiamo noi.</small></li></ul></div>
      <footer>Controllo sui documenti, fatto dal geometra dello studio iscritto all'Albo <span class="dc">nome e numero</span>. Non sostituisce l'atto del notaio.</footer>
    </article>'''

SOVRA = '''<div class="sovra" id="sovra">
      <svg viewBox="0 0 340 250" role="img" aria-label="Disegno di esempio: la pianta sulle carte e la casa vera, una sopra l'altra. Un muro è in un punto diverso e c'è una veranda che sulle carte non c'è.">
        <g fill="none" stroke="#F3EEE4" stroke-width="1.4" opacity=".75"><rect x="40" y="40" width="220" height="140"/><path d="M150 40v84M40 124h110M150 124h30M210 124h50"/></g>
        <g class="reale" fill="none" stroke="#F3EEE4" stroke-width="3.2"><rect x="40" y="40" width="220" height="140"/><path d="M40 124h110M210 124h50"/></g>
        <g class="diff" fill="none" stroke-width="3.2">
          <path d="M150 40v84M150 124h30" stroke="#F2C230" stroke-dasharray="7 5"/>
          <path d="M180 40v84M180 124h30" stroke="#E3866C"/>
          <path d="M260 124h46v56h-46" stroke="#E3866C"/>
          <path d="M260 124h46v56h-46z" fill="rgba(227,134,108,.16)" stroke="none"/>
        </g>
        <g font-family="Raleway,sans-serif" font-size="10" font-weight="600" letter-spacing="1" fill="#A9B1BF">
          <text x="40" y="28">ESEMPIO · NON È UNA CASA VERA</text>
          <g class="diff"><text x="266" y="200" fill="#E3866C">VERANDA</text></g>
        </g>
      </svg>
      <div>
        <div class="cursore">
          <label for="v">Sovrapponi le carte alla casa</label>
          <input id="v" type="range" min="0" max="100" value="100" aria-describedby="vcapi">
          <div class="capi" id="vcapi"><span>Solo le carte</span><span>Carte e casa insieme</span></div>
        </div>
        <div class="legenda">
          <span class="g"><i></i>Giallo tratteggiato: sulle carte c'è, nella casa no.</span>
          <span><i></i>Rosso: nella casa c'è, sulle carte no.</span>
        </div>
      </div>
    </div>'''

REGOLE = '''<div class="franco">
      <p><strong>Chi controlla la casa non è chi la vende.</strong> Te lo diciamo noi per primi. E abbiamo tre regole:</p>
      <ol class="regole">
        <li>La scheda è tua. La puoi portare a un'altra agenzia o al tuo notaio.</li>
        <li>Il controllo ha il suo prezzo, staccato dalla vendita.</li>
        <li>Non devi decidere niente sul momento.</li>
      </ol>
      <p class="nota-p"><span class="dc">regole proposte: le decide lo studio, con commercialista e Collegio</span></p>
    </div>'''

IMM = f'''<div class="lato" data-lato="imm" id="immobiliare" hidden>
<section class="sez testa"><div class="dentro">
  <p class="et">Immobiliare</p>
  <h2 class="tit6" style="margin-top:.7rem">Vendere o comprare casa, con le carte già controllate.</h2>
  <p class="intro" style="margin-top:.9rem">L'agenzia dello studio. Prima di ogni vendita, i geometri guardano le carte della casa. <span class="dc">quando apre l'agenzia</span></p>
  <nav class="stanze" aria-label="Le due situazioni">
    <a href="#i-vendo"><span class="l">A</span><span class="nome">Vendo una casa</span><span class="giu">Come funziona</span></a>
    <a href="#i-compro"><span class="l">B</span><span class="nome">Compro una casa</span><span class="giu">Cosa controlliamo</span></a>
  </nav>
</div></section>

<section class="sez chiaro"><div class="dentro">
  <p class="et">La differenza</p>
  <h3 class="tit5" style="margin-top:.6rem;max-width:20em">Ogni casa in vendita ha la sua scheda.</h3>
  <p style="margin-top:.8rem;max-width:34em;color:var(--sec)">Cosa abbiamo controllato, cosa c'è da sistemare, e cosa no. Prima che tu firmi.</p>
  {SCHEDA}
  <div class="ponte"><p>La scheda la fanno i geometri dello studio, nella Progettazione.</p><a href="#progettazione" data-vai="pro">Vai alla Progettazione</a></div>
</div></section>

<section class="sez"><div class="dentro">
  <p class="et">Case in vendita</p>
  <h3 class="tit5" style="margin-top:.6rem">Ogni annuncio con la sua scheda.</h3>
  <ul class="case">
    <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
    <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
    <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
  </ul>
  <p class="nota-p" style="margin-top:1rem"><span class="dc">quando apre l'agenzia</span> Fino ad allora qui non ci sono annunci.</p>
</div></section>

<section class="sez chiaro"><div class="dentro due-col">
  <div id="i-vendo">
    <p class="et">A · Vendo</p>
    <h3 class="tit5" style="margin-top:.6rem">Prima le carte, poi l'annuncio.</h3>
    <ol class="passi" style="display:block;border-top:0">
      <li><span class="n">01</span><span class="nome">La telefonata</span>Ci dici dov'è la casa e cosa sai delle carte.</li>
      <li><span class="n">02</span><span class="nome">Il controllo</span>Il geometra guarda le carte e la casa. Ti dà la scheda.</li>
      <li><span class="n">03</span><span class="nome">Il prezzo e l'annuncio</span>Con la scheda allegata, chi compra sa già cosa trova.</li>
      <li><span class="n">04</span><span class="nome">Visite e rogito</span>Ti accompagniamo fino dal notaio.<span class="chi"><span class="dc">passi da confermare</span></span></li>
    </ol>
  </div>
  <div id="i-compro">
    <p class="et">B · Compro</p>
    <h3 class="tit5" style="margin-top:.6rem">Prima di firmare, sai cosa compri.</h3>
    <ul class="elenco" style="display:block">
      <li><span class="l">1</span><span class="nome">La scheda della casa</span><span class="d">Per le case che vendiamo noi c'è già.</span></li>
      <li><span class="l">2</span><span class="nome">Una casa trovata altrove</span><span class="d">La possiamo controllare lo stesso, prima della proposta. <span class="dc">da confermare</span></span></li>
      <li><span class="l">3</span><span class="nome">Il mutuo</span><span class="d">Ti presentiamo un mediatore creditizio. <span class="dc">partner</span></span></li>
    </ul>
  </div>
</div></section>

<section class="sez"><div class="dentro">
  <p class="et">Chi ti segue</p>
  <h3 class="tit5" style="margin-top:.6rem">Due persone, due mestieri.</h3>
  <ul class="chi">
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Agente immobiliare</span><span class="nome"><span class="dc">nome</span></span>Ti segue nella vendita o nell'acquisto. <span class="dc">iscrizione</span></span></li>
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Geometra</span><span class="nome"><span class="dc">nome</span></span>Controlla le carte e firma la scheda. <span class="dc">numero d'Albo</span></span></li>
  </ul>
  {REGOLE}
  <p class="et" style="margin-top:2.25rem">Partner di questa parte</p>
  <ul class="partner"><li>Notaio</li><li>Mediatore creditizio</li><li>Perito</li></ul>
  <p class="nota-p" style="margin-top:.6rem"><span class="dc">nomi dei partner</span></p>
</div></section>
</div>'''

PRO = f'''<div class="lato" data-lato="pro" id="progettazione" hidden>
<section class="sez testa"><div class="dentro">
  <p class="et">Progettazione</p>
  <h2 class="tit6" style="margin-top:.7rem">Progetti, pratiche e Catasto. Dal 1985, a Lamporecchio.</h2>
  <p class="intro" style="margin-top:.9rem">Lo studio dei geometri. Disegniamo la casa nuova e mettiamo in regola le carte di quella che c'è.</p>
  <nav class="stanze" aria-label="Le due situazioni">
    <a href="#p-carte"><span class="l">C</span><span class="nome">Sistemo le carte</span><span class="giu">Cosa controlliamo</span></a>
    <a href="#p-costruisco"><span class="l">D</span><span class="nome">Costruisco o ristrutturo</span><span class="giu">Come lavoriamo</span></a>
  </nav>
</div></section>

<section class="sez scuro" id="p-carte"><div class="dentro">
  <p class="et">C · Le carte</p>
  <h3 class="tit5" style="margin-top:.6rem;max-width:20em">Mettiamo le carte sopra la casa vera.</h3>
  <p style="margin-top:.8rem;max-width:34em;color:var(--sec)">Catasto e Comune non sono la stessa cosa. Li guardiamo tutti e due, e li confrontiamo con la casa.</p>
  {SOVRA}
</div></section>

<section class="sez"><div class="dentro">
  <p class="et">Poi te lo scriviamo</p>
  <h3 class="tit5" style="margin-top:.6rem;max-width:20em">Cosa abbiamo controllato. E anche cosa no.</h3>
  {SCHEDA}
</div></section>

<section class="sez chiaro" id="p-costruisco"><div class="dentro">
  <p class="et">D · Costruisco o ristrutturo</p>
  <h3 class="tit5" style="margin-top:.6rem">Quattro passi. Il primo è una telefonata.</h3>
  <ol class="passi">
    <li><span class="n">01</span><span class="nome">La telefonata</span>Ci dici cosa vuoi fare. Ti diciamo cosa serve.</li>
    <li><span class="n">02</span><span class="nome">Il sopralluogo</span>Veniamo a vedere e misuriamo.</li>
    <li><span class="n">03</span><span class="nome">Il progetto</span>Lo disegniamo con te, poi lo portiamo in Comune.</li>
    <li><span class="n">04</span><span class="nome">I lavori e il Catasto</span>Seguiamo il cantiere e aggiorniamo le carte.<span class="chi"><span class="dc">passi da confermare</span></span></li>
  </ol>
  <div class="due">
    <div><h4>Dipende da noi</h4><ul><li><span>Sopralluogo</span><span class="dc">giorni</span></li><li><span>Progetto</span><span class="dc">settimane</span></li></ul></div>
    <div><h4>Dipende dagli uffici</h4><ul><li><span>Risposta del Comune</span><span class="dc">tempi di legge</span></li><li><span>Catasto</span><span class="dc">giorni</span></li></ul></div>
  </div>
</div></section>

<section class="sez"><div class="dentro">
  <p class="et">Quello che facciamo</p>
  <h3 class="tit5" style="margin-top:.6rem">Tutto quello che riguarda le carte e il progetto della casa.</h3>
  <ul class="elenco">
    <li><span class="l">1</span><span class="nome">Case nuove</span><span class="d">Dal disegno al permesso.</span></li>
    <li><span class="l">2</span><span class="nome">Ristrutturazioni</span><span class="d">Progetto e pratiche in Comune.</span></li>
    <li><span class="l">3</span><span class="nome">Catasto</span><span class="d">Planimetrie, accatastamenti, volture.</span></li>
    <li><span class="l">4</span><span class="nome">Carte in regola</span><span class="d">Controllo prima di vendere o di comprare.</span></li>
    <li><span class="l">5</span><span class="nome">Successioni, rilievi, stime</span><span class="d"><span class="dc">da confermare</span></span></li>
    <li><span class="l">6</span><span class="nome">Cantiere e sicurezza</span><span class="d"><span class="dc">da confermare</span></span></li>
  </ul>
  <ul class="chi">
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Geometra</span><span class="nome"><span class="dc">nome</span></span>Firma i progetti e le pratiche. <span class="dc">numero d'Albo</span></span></li>
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Il fondatore</span><span class="nome"><span class="dc">nome</span></span>Ha aperto lo studio nel 1985.</span></li>
  </ul>
  <p class="et" style="margin-top:2.25rem">Partner di questa parte</p>
  <ul class="partner"><li>Impresa edile</li><li>Ingegnere</li><li>Impiantista</li><li>Architetto</li></ul>
  <p class="nota-p" style="margin-top:.6rem"><span class="dc">nomi dei partner</span></p>
  <div class="ponte"><p>Casa in regola, e ora la vuoi vendere?</p><a href="#immobiliare" data-vai="imm">Passa all'Immobiliare</a></div>
</div></section>
</div>'''

BIVIO = '''<section class="sez bivio" id="bivio"><div class="dentro">
  <p class="et">Da dove partiamo?</p>
  <h2 class="tit5" style="margin-top:.6rem">Due parti, un solo studio.</h2>
  <div class="porte">
    <a class="porta" href="#immobiliare" data-vai="imm" data-lato="imm"><span class="k">Immobiliare</span><span class="t">Vendere o comprare casa</span>
      <ul><li>Vendo una casa</li><li>Compro una casa</li><li>Case in vendita, con la scheda</li></ul><span class="vai">Entra nell'Immobiliare</span></a>
    <a class="porta" href="#progettazione" data-vai="pro" data-lato="pro"><span class="k">Progettazione</span><span class="t">Progetti, pratiche e Catasto</span>
      <ul><li>Sistemo le carte della casa</li><li>Costruisco o ristrutturo</li><li>Catasto e successioni</li></ul><span class="vai">Entra nella Progettazione</span></a>
  </div>
  <p class="nonso">Non sai da dove partire? <a href="#contatti">Chiamaci: te lo diciamo noi.</a></p>
</div></section>'''

CHIUSURA = f'''<section class="sez scuro chiusura" id="contatti"><div class="dentro">
  <p class="et">Contatti</p>
  <h2 class="tit6" style="margin-top:.7rem">Dicci cosa devi fare con la casa.</h2>
  <p class="intro" style="margin-top:.9rem">Al resto pensiamo dopo, insieme.</p>
  <div class="azioni">
    <a class="btn" href="#contatti">{TEL}<span data-chiama>Chiama lo studio</span></a>
    <a class="btn-l" href="#contatti">Scrivi su WhatsApp</a>
  </div>
  <p class="sotto-btn" style="color:var(--grigio)"><span class="dc">un numero o due? agenzia e studio</span></p>
  <div class="dopo"><h3>Cosa succede dopo</h3><ul>
    <li>Ti risponde una persona. <span class="dc">orari · entro quanto</span></li>
    <li>Ti dice cosa serve per cominciare, e cosa no.</li>
    <li>Se vuoi, fissate il sopralluogo. Niente impegni prima.</li></ul></div>
</div></section>
<footer class="pie"><div class="dentro"><span>Studio Desideri · Lamporecchio (PT) <span class="dc">indirizzo, partita IVA, Albo</span></span><span>Privacy · Cookie</span></div></footer>'''


def pagina(n, nome, idea, stile, testata_cambio, scelta, barra, js=''):
    return f'''<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0F1E38">
<title>Variante {n} · {nome} — Studio Desideri</title>
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="strade.css">
<style>
/* VARIANTE {n} · {nome.upper()}
   {idea} */
{stile}
</style>
</head>
<body>
<a class="vai" href="#lato">Salta al contenuto</a>
<header class="testata"><div class="dentro">
  <a href="#" aria-label="Studio Desideri, inizio pagina"><img src="logo/logo-per-fondi-chiari.svg" alt="Studio Desideri" width="180" height="80"></a>
  {testata_cambio}
  <a class="btn chiama" href="#contatti">{TEL}<span data-chiama>Chiama lo studio</span></a>
</div></header>

<main>
<section class="apertura">
  <span class="film">Qui parte il filmato già approvato</span>
  <div class="dentro">
    <p class="et">Dal 1985 · Lamporecchio, Toscana</p>
    <h1 class="tit7">Dal progetto alla casa.</h1>
    <p class="sub">Immobiliare e progettazione, con una rete di partner di fiducia.</p>
    {scelta}
    <p class="nonso">Non sai da dove partire? <a href="#contatti">Chiama lo studio</a></p>
  </div>
</section>

<div id="lato">
{BIVIO}
{IMM}
{PRO}
</div>

{CHIUSURA}
</main>

{barra}

<script>{js}</script>
<script src="strade.js"></script>
</body>
</html>
'''

# ---------- VARIANTE 1 · LA RIGA DEL LOGO ----------
V1_STILE = '''/* la scelta nell'apertura: le due parole del logo, grandi, divise dal punto */
.scelta{display:grid;grid-template-columns:1fr auto 1fr;align-items:stretch;margin-top:.7rem;max-width:36rem}
.scelta a{display:flex;flex-direction:column;justify-content:center;gap:.35rem;min-height:96px;padding:.9rem .85rem;border:1px solid var(--crema);text-decoration:none;background:rgba(15,30,56,.55);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.scelta a b{font:600 .8125rem/1.1 var(--testo);letter-spacing:.14em;text-transform:uppercase}
.scelta a span{font-size:var(--t1);color:var(--crema);opacity:.92;line-height:1.35}
.scelta a:hover{background:var(--crema);color:var(--notte)} .scelta a:hover span{color:var(--notte)}
.scelta i{align-self:center;font:500 1.6rem/1 var(--titoli);color:var(--cotto);font-style:normal;padding:0 .45rem}
@media (min-width:30rem){ .scelta a b{font-size:.9375rem;letter-spacing:.16em} }

/* il cambio: la riga del logo che fa da pulsante. Sul telefono in basso, sul computer nella testata */
.cambio{display:flex;align-items:stretch;border:1px solid var(--notte);flex:1;min-width:0}
.cambio a{flex:1;display:flex;align-items:center;justify-content:center;min-height:48px;padding:0 .55rem;font:600 .875rem/1.1 var(--testo);text-decoration:none;color:var(--ardesia);white-space:nowrap}
.cambio a[aria-current]{background:var(--notte);color:var(--crema)}
.cambio i{display:flex;align-items:center;font-style:normal;color:var(--mattone);font-weight:600;padding:0 .1rem}
.cambio a[aria-current]+i,.cambio i:has(+a[aria-current]){visibility:hidden}
.testata .cambio{display:none}
@media (min-width:56rem){
  .barra{display:none} body{padding-bottom:0}
  .testata .cambio{display:flex;flex:none;border:0;margin-left:auto;margin-right:1.25rem}
  .testata .cambio a{font-size:.8125rem;letter-spacing:.16em;text-transform:uppercase;padding:0 .4rem;background:none!important;color:var(--ardesia);position:relative;min-height:44px}
  .testata .cambio a[aria-current]{color:var(--notte)}
  .testata .cambio a[aria-current]::after{content:"";position:absolute;left:.4rem;right:.4rem;bottom:6px;height:2px;background:var(--acc,var(--mattone))}
  .testata .cambio i{visibility:visible!important;padding:0 .2rem}
}'''
V1_TESTATA = '''<nav class="cambio" aria-label="Le due parti dello studio"><a href="#immobiliare" data-vai="imm">Immobiliare</a><i aria-hidden="true">·</i><a href="#progettazione" data-vai="pro">Progettazione</a></nav>'''
V1_SCELTA = '''<p class="domanda">Da dove partiamo?</p>
    <nav class="scelta" aria-label="Scegli la parte dello studio">
      <a href="#immobiliare" data-vai="imm"><b>Immobiliare</b><span>Vendere o comprare casa</span></a>
      <i aria-hidden="true">·</i>
      <a href="#progettazione" data-vai="pro"><b>Progettazione</b><span>Progetti, pratiche, Catasto</span></a>
    </nav>'''
V1_BARRA = f'''<div class="barra" role="region" aria-label="Cambia parte e chiama">
  <nav class="cambio" aria-label="Le due parti dello studio"><a href="#immobiliare" data-vai="imm">Immobiliare</a><i aria-hidden="true">·</i><a href="#progettazione" data-vai="pro">Progettazione</a></nav>
  <a class="btn" href="#contatti">{TEL}<span class="p">Chiama</span></a>
</div>'''

# ---------- VARIANTE 2 · FRONTE E RETRO ----------
V2_STILE = '''/* l'apertura divisa in due: a sinistra la casa com'è (fronte), a destra la stessa casa sulla carta (retro) */
.apertura::after{content:"";position:absolute;inset:0;clip-path:polygon(62% 0,100% 0,100% 100%,38% 100%);-webkit-backdrop-filter:grayscale(1) contrast(1.15) brightness(.55);backdrop-filter:grayscale(1) contrast(1.15) brightness(.55);background:linear-gradient(rgba(23,40,71,.55),rgba(23,40,71,.55)),repeating-linear-gradient(0deg,rgba(243,238,228,.16) 0 1px,transparent 1px 24px),repeating-linear-gradient(90deg,rgba(243,238,228,.16) 0 1px,transparent 1px 24px);pointer-events:none}
.apertura .dentro{z-index:1}
.lati{display:grid;grid-template-columns:1fr 1fr;gap:.6rem;margin-top:.7rem;max-width:36rem}
.lati a{display:flex;flex-direction:column;gap:.3rem;min-height:96px;justify-content:flex-end;padding:.85rem;text-decoration:none;border:1px solid var(--crema)}
.lati a small{font:600 .6875rem/1 var(--testo);letter-spacing:.14em;text-transform:uppercase;color:var(--cotto)}
.lati a b{font:500 var(--t4)/1.1 var(--titoli)}
.lati a span{font-size:var(--t1);line-height:1.35}
.lati .fr{background:rgba(243,238,228,.94);color:var(--notte)} .lati .fr small{color:var(--mattone)}
.lati .re{background:rgba(23,40,71,.82);color:var(--crema);background-image:repeating-linear-gradient(0deg,rgba(243,238,228,.14) 0 1px,transparent 1px 16px),repeating-linear-gradient(90deg,rgba(243,238,228,.14) 0 1px,transparent 1px 16px)}
.lati a:hover b{text-decoration:underline;text-underline-offset:.2em}

/* il retro: la Progettazione è su carta millimetrata, la scrittura resta scura sul chiaro */
.lato[data-lato="pro"] .sez:not(.scuro){background-color:#fff;background-image:linear-gradient(rgba(36,56,91,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(36,56,91,.07) 1px,transparent 1px),linear-gradient(rgba(36,56,91,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(36,56,91,.035) 1px,transparent 1px);background-size:40px 40px,40px 40px,8px 8px,8px 8px}
.lato[data-lato="imm"] .sez.testa{background:var(--crema)}

/* il cambio: l'angolo del foglio piegato. Sotto la piega si vede l'altra faccia */
.barra{justify-content:space-between}
.barra .btn{flex:1}
.piega{position:relative;flex:none;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;min-height:48px;min-width:9.5rem;padding:.35rem .8rem .35rem 2.6rem;text-decoration:none;border:1px solid var(--notte);overflow:hidden;text-align:right}
.piega small{font:600 .6875rem/1.1 var(--testo);letter-spacing:.12em;text-transform:uppercase}
.piega b{font:500 var(--t3)/1.15 var(--titoli)}
.piega::before{content:"";position:absolute;left:0;top:0;width:2.1rem;height:2.1rem;background:linear-gradient(135deg,var(--faccia) 50%,rgba(15,30,56,.25) 50%,transparent 62%);}
.piega[data-vai="pro"]{--faccia:var(--crema);background-color:#fff;color:var(--notte);background-image:linear-gradient(rgba(36,56,91,.14) 1px,transparent 1px),linear-gradient(90deg,rgba(36,56,91,.14) 1px,transparent 1px);background-size:8px 8px}
.piega[data-vai="pro"] small{color:#24385B}
.piega[data-vai="imm"]{--faccia:#fff;background:var(--crema);color:var(--notte)}
.piega[data-vai="imm"] small{color:var(--mattone)}
.piega[hidden]{display:none}
@media (min-width:56rem){
  body{padding-bottom:7rem}
  .barra{left:auto;right:1.5rem;bottom:1.5rem;width:auto;border:0;background:none;padding:0;box-shadow:none}
  .barra .btn{display:none}
  .piega{min-width:13rem;min-height:76px;box-shadow:0 10px 30px rgba(15,30,56,.2);border-width:2px}
  .piega::before{width:2.8rem;height:2.8rem}
  .piega b{font-size:var(--t4)}
}

/* girare il foglio: la nuova faccia entra dall'angolo in basso a destra */
@keyframes gira{from{clip-path:polygon(100% 100%,100% 100%,100% 100%)}to{clip-path:polygon(100% 100%,-100% 100%,100% -100%)}}
html.gira::view-transition-old(root){animation:none}
html.gira::view-transition-new(root){animation:gira .55s cubic-bezier(.6,.05,.3,1)}'''
V2_SCELTA = '''<p class="domanda">Da che parte del foglio cominciamo?</p>
    <nav class="lati" aria-label="Scegli la parte dello studio">
      <a class="fr" href="#immobiliare" data-vai="imm"><small>Fronte</small><b>Immobiliare</b><span>La casa com'è: vendere o comprare.</span></a>
      <a class="re" href="#progettazione" data-vai="pro"><small>Retro</small><b>Progettazione</b><span>La casa sulla carta: progetti e pratiche.</span></a>
    </nav>'''
V2_BARRA = f'''<div class="barra" role="region" aria-label="Chiama e gira il foglio">
  <a class="btn" href="#contatti">{TEL}<span class="p" data-chiama>Chiama lo studio</span></a>
  <a class="piega cambio" href="#progettazione" data-vai="pro" data-gira hidden><small>Gira il foglio</small><b data-altro>Progettazione</b></a>
</div>'''
V2_JS = '''window.GIRA=function(fai){ var h=document.documentElement; h.classList.add('gira'); var t=document.startViewTransition(fai); t.finished.then(function(){ h.classList.remove('gira'); }); return t; };'''

# ---------- VARIANTE 3 · LA LIVELLA ----------
V3_STILE = '''/* la livella: due parole dentro la fiala, la bolla va dalla parte che scegli. Senza scelta resta «in bolla», al centro */
.livella{position:relative;display:grid;grid-template-columns:1fr 1fr;border:1.5px solid var(--notte);border-radius:999px;background:var(--notte);color:var(--crema);overflow:hidden;isolation:isolate}
.livella a{position:relative;z-index:2;display:flex;align-items:center;justify-content:center;min-height:48px;padding:0 .8rem;font:600 .875rem/1.1 var(--testo);text-decoration:none;white-space:nowrap;transition:color .3s}
.livella a[aria-current]{color:var(--notte)}
.livella::before,.livella::after{content:"";position:absolute;top:22%;bottom:22%;width:1.5px;background:var(--cotto);z-index:1;opacity:.9}
.livella::before{left:calc(50% - 15px)} .livella::after{left:calc(50% + 13px)}
.bolla{position:absolute;z-index:1;top:4px;bottom:4px;left:calc(50% - 10px);width:20px;border-radius:999px;background:radial-gradient(ellipse at 35% 30%,#fff 0 22%,var(--crema) 60%,#E5DCC9 100%);box-shadow:inset 0 -2px 4px rgba(15,30,56,.18);transition:left .38s cubic-bezier(.5,.1,.25,1.25),width .38s cubic-bezier(.5,.1,.25,1.25)}
.livella[data-pos="imm"] .bolla{left:4px;width:calc(50% - 6px)}
.livella[data-pos="pro"] .bolla{left:calc(50% + 2px);width:calc(50% - 6px)}
.livella[data-pos="imm"]::before,.livella[data-pos="imm"]::after,.livella[data-pos="pro"]::before,.livella[data-pos="pro"]::after{opacity:.35}

/* nell'apertura la livella è grande */
.apertura .livella{margin-top:.8rem;max-width:30rem;border-color:var(--crema);background:rgba(15,30,56,.72)}
.apertura .livella a{min-height:64px;font-size:var(--t2)}
.apertura .livella .bolla{width:24px;left:calc(50% - 12px)}
.apertura .livella[data-pos="imm"] .bolla{left:5px;width:calc(50% - 8px)}
.apertura .livella[data-pos="pro"] .bolla{left:calc(50% + 3px);width:calc(50% - 8px)}
.inbolla{font-size:var(--t1);color:var(--crema);margin-top:.5rem;opacity:.9}

/* sul telefono in basso con «Chiama»; sul computer in basso al centro, staccata */
.barra .livella{flex:1;min-width:0}
.barra .livella a{padding:0 .35rem;font-size:.8125rem}
@media (min-width:56rem){
  body{padding-bottom:6rem}
  .barra{left:50%;right:auto;bottom:1.25rem;width:auto;transform:translate(-50%,160%);border:1px solid var(--notte);border-radius:999px;padding:6px;box-shadow:0 10px 30px rgba(15,30,56,.2)}
  .barra.su{transform:translate(-50%,0)}
  .barra .livella{flex:none;width:22rem}
  .barra .btn{border-radius:999px}
}'''
V3_SCELTA = '''<p class="domanda">Da che parte cominciamo?</p>
    <nav class="livella cambio" aria-label="Scegli la parte dello studio"><span class="bolla" aria-hidden="true"></span><a href="#immobiliare" data-vai="imm">Immobiliare</a><a href="#progettazione" data-vai="pro">Progettazione</a></nav>
    <p class="inbolla" aria-hidden="true">La bolla va dalla parte che scegli.</p>'''
V3_BARRA = f'''<div class="barra" role="region" aria-label="Cambia parte e chiama">
  <nav class="livella cambio" aria-label="Le due parti dello studio"><span class="bolla" aria-hidden="true"></span><a href="#immobiliare" data-vai="imm">Immobiliare</a><a href="#progettazione" data-vai="pro">Progettazione</a></nav>
  <a class="btn" href="#contatti">{TEL}<span class="p">Chiama</span></a>
</div>'''

VARIANTI = [
    ('variante-1.html', 1, 'La riga del logo',
     "Sotto il logo c'è già scritto IMMOBILIARE · PROGETTAZIONE. Quelle due parole diventano la scelta e poi il cambio: sul telefono in basso, sul computer nella testata.",
     V1_STILE, V1_TESTATA, V1_SCELTA, V1_BARRA, ''),
    ('variante-2.html', 2, 'Fronte e retro',
     "Il foglio ha due facce: davanti la casa com'è (Immobiliare), dietro la casa sulla carta millimetrata (Progettazione). Per cambiare si gira il foglio dall'angolo piegato.",
     V2_STILE, '', V2_SCELTA, V2_BARRA, V2_JS),
    ('variante-3.html', 3, 'La livella',
     "Lo strumento del geometra: due parole dentro la fiala, la bolla va dalla parte che scegli. Prima della scelta resta in bolla, al centro. In basso sia sul telefono sia sul computer.",
     V3_STILE, '', V3_SCELTA, V3_BARRA, ''),
]

for f, n, nome, idea, stile, testata, scelta, barra, js in VARIANTI:
    (QUI / f).write_text(pagina(n, nome, idea, stile, testata, scelta, barra, js), encoding='utf-8')
    print('scritto', f)
