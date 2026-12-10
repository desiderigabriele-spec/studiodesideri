# Genera prova.html: le 5 proposte per la prima schermata della home (10 dicembre 2026).
# Uso: dalla cartella della proposta, python3 strumenti/genera.py
# La testata e la sezione «Chi siamo» sono prese dalla prova del sito (../2026-12-10-scelta/home.html),
# così la prima schermata si vede con quello che c'è sopra e sotto. Nessun codice di terzi.
import re, pathlib

QUI = pathlib.Path(__file__).resolve().parent.parent
SITO = (QUI.parent / '2026-12-10-scelta' / 'home.html').read_text()

def tra(testo, inizio, fine):
    a = testo.index(inizio); b = testo.index(fine, a)
    return testo[a:b]

testata = tra(SITO, '<header class="testata">', '<div class="mega"') + '</header>'
testata = re.sub(r'href="[^"#]*(#[^"]*)?"', 'href="#chi-siamo"', testata)
testata = testata.replace('href="#chi-siamo" aria-label="Studio Desideri, home"', 'href="#" aria-label="Studio Desideri, home"')
chi = tra(SITO, '<section class="sez" id="chi-siamo">', '<section class="sez chiaro" id="cosa">')

TEL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z" stroke-linejoin="round"/></svg>'
FR = '<svg class="fr" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TETTO = '<svg class="tetto-m" viewBox="0 0 30 11" aria-hidden="true"><path d="M1 10 L15 2 L29 10"/><path d="M21 5.5V1.5h3v5"/></svg>'
DC = lambda t: f'<span class="dc">{t}</span>'

def chiama(testo='Chiama lo studio'):
    return f'<a class="btn" href="#contatti">{TEL}{testo}</a>'

def media(cls, tel='h', didas='su'):
    """La foto finale del filmato; il filmato ci parte sopra (prova.js). tel = versione sul telefono: h orizzontale, v verticale."""
    src_tel = 'film/fine-verticale-v7.webp' if tel == 'v' else 'film/fine-orizzontale-v7.webp'
    return (f'<div class="media {cls}" data-tel="{tel}">'
            f'<picture><source media="(min-width:56rem)" srcset="film/fine-orizzontale-v7.webp"><img src="{src_tel}" alt="" width="1920" height="1080"></picture>'
            f'<span class="didas didas-{didas}"><span class="dt">Immagine illustrativa</span>'
            f'<button type="button" class="ferma" hidden aria-label="Ferma il filmato"><span class="ic" aria-hidden="true"></span></button></span></div>')

def porte(stile='', primo='imm'):
    """I due riquadri, senza vetro e senza velo: testo su fondo pieno, foto (o video sul computer) in una cornice a parte."""
    imm = (f'<a class="po" href="#chi-siamo"><span class="th"><img src="img/d3-finestra-q.webp" alt="" loading="lazy">'
           f'<video class="mini" muted loop playsinline preload="none" disablepictureinpicture tabindex="-1" aria-hidden="true" poster="video/imm-pc.webp"><source src="video/imm-pc.mp4" type="video/mp4"></video></span>'
           f'<span class="k">01 · In apertura</span><span class="t">Immobiliare</span>'
           f'<span class="d">Vendita e affitto, con le carte controllate dallo studio</span></a>')
    pro = (f'<a class="po" href="#chi-siamo"><span class="th"><img src="img/c-tavolo-q.webp" alt="" loading="lazy">'
           f'<video class="mini" muted loop playsinline preload="none" disablepictureinpicture tabindex="-1" aria-hidden="true" poster="video/pro-pc.webp"><source src="video/pro-pc.mp4" type="video/mp4"></video></span>'
           f'<span class="k">02 · Studio tecnico</span><span class="t">Progettazione</span>'
           f'<span class="d">Progetti, pratiche in Comune e Catasto</span></a>')
    coppia = imm + pro if primo == 'imm' else pro + imm
    return (f'<nav class="porte-n {stile}" aria-label="Le due parti dello studio">{coppia}'
            f'<p class="mini-n" hidden><span>Video: scene d\'esempio, non sono nostri clienti</span>'
            f'<button type="button" class="mini-f" aria-label="Ferma i video dei riquadri"><span class="ic" aria-hidden="true"></span></button></p></nav>')

def stato(nome, desc, tag, presto=False):
    return (f'<a class="riga{" presto" if presto else ""}" href="#chi-siamo"><span class="rt">{nome}</span>'
            f'<span class="tag">{tag}</span><span class="rd">{desc}</span>{FR}</a>')

# ------------------------------------------------------------------ le cinque proposte
P = {}

# 1 · Il frontespizio: come la prima pagina di un libro di architettura. Testo su crema, la foto è una tavola con la didascalia sotto.
P[1] = ('Il frontespizio', f'''
<section class="pr e1" aria-label="Benvenuto">
  <div class="gr">
    <div class="tx">
      <p class="testa"><span class="fo">Studio di geometri</span></p>
      <div class="giu-b">
        <h1 class="ti"><span>Progettiamo case.</span> <span>Controlliamo le carte.</span></h1>
        <p class="sf">Case nuove e ristrutturazioni, pratiche in Comune e Catasto. Presto anche l'agenzia immobiliare dello studio.</p>
        <p class="impronta">{TETTO}<span class="fo">Lamporecchio (PT) · dal 1985</span></p>
        <p class="azioni-e">{chiama()}<a class="lk" href="#chi-siamo">Come controlliamo le carte</a></p>
      </div>
    </div>
    <figure class="tavola">{media('m1', 'h', 'sotto')}<figcaption>Interno di casale toscano. Immagine illustrativa, non è un immobile dello studio.</figcaption></figure>
  </div>
  {porte('crema')}
</section>''')

# 2 · Il cartiglio: la foto intera, senza velo; le parole stanno in un riquadro bianco pieno, come il cartiglio in basso a destra
#     di ogni tavola di progetto: titolo, poi i campi (dal, sede, agenzia) e il pulsante nella cella in basso a destra.
#     Niente numeri di tavola, scala, firme o timbri (il timbro lo rilascia solo il Collegio).
P[2] = ('Il cartiglio', f'''
<section class="pr e2" aria-label="Benvenuto">
  <div class="scena">
    {media('m2', 'h', 'su')}
    <div class="lettera">
      <p class="fo">Studio di geometri</p>
      <h1 class="ti">Prima le carte, poi la casa.</h1>
      <p class="sf">Progetti, pratiche in Comune e Catasto. Se vendi o compri casa, controlliamo i documenti e scriviamo cosa abbiamo controllato e cosa no. {DC('da confermare')}</p>
      <div class="campi">
        <p class="campo"><span class="k">Dal</span><span class="v">1985</span></p>
        <p class="campo"><span class="k">Sede</span><span class="v">Lamporecchio (PT)</span></p>
        <p class="campo"><span class="k">Agenzia immobiliare</span><span class="v">In apertura</span></p>
        <p class="campo cella">{chiama()}</p>
      </div>
    </div>
  </div>
  {porte()}
</section>''')

# 3 · Oggi e presto: il blu dello studio come campo pieno accanto alla foto (non più un filtro sopra). Dice cosa c'è oggi e cosa arriva.
P[3] = ('Oggi e presto', f'''
<section class="pr e3" aria-label="Benvenuto">
  {media('m3', 'h', 'su')}
  <div class="pannello">
    <p class="fo">Lamporecchio (PT) · Toscana</p>
    <h1 class="ti"><span>Geometri dal 1985.</span> <span class="presto">L'agenzia apre presto.</span></h1>
    <p class="sf">Progetti, pratiche in Comune e Catasto. E prima di vendere o comprare casa, controlliamo le carte.</p>
    <p class="azioni-e">{chiama()}</p>
    <nav class="righe" aria-label="Le due parti dello studio">
      {stato('Progettazione', 'Case nuove, ristrutturazioni, pratiche e Catasto', 'Attiva')}
      {stato('Immobiliare', 'Vendita e affitto, con le carte controllate dallo studio', 'In apertura', True)}
    </nav>
  </div>
</section>''')

# 4 · L'indice: come l'indice di una monografia. Foto grande a sinistra, a destra chi siamo e le due parti, con «oggi» e «presto» al posto dei numeri di pagina.
P[4] = ('L\'indice', f'''
<section class="pr e4" aria-label="Benvenuto">
  <figure class="fronte">{media('m4', 'h', 'sotto')}<figcaption>Immagine illustrativa, non è un immobile dello studio.</figcaption></figure>
  <div class="colonna">
    <div class="su">
      <h1 class="ti">Geometri dal 1985, a Lamporecchio.</h1>
      <p class="sf">Prima di vendere o comprare casa, controlliamo le carte e scriviamo cosa abbiamo controllato e cosa no. {DC('da confermare')}</p>
      <p class="azioni-e">{chiama()}</p>
    </div>
    <nav class="indice" aria-label="Le due parti dello studio">
      <a href="#chi-siamo"><span class="n">I</span><span class="th"><img src="img/c-tavolo-q.webp" alt="" loading="lazy"><video class="mini" muted loop playsinline preload="none" disablepictureinpicture tabindex="-1" aria-hidden="true" poster="video/pro-pc.webp"><source src="video/pro-pc.mp4" type="video/mp4"></video></span><span class="it"><span class="t">Progettazione</span><span class="d">Progetti, pratiche in Comune, Catasto</span></span><span class="st">Dal 1985</span></a>
      <a href="#chi-siamo"><span class="n">II</span><span class="th"><img src="img/d3-finestra-q.webp" alt="" loading="lazy"><video class="mini" muted loop playsinline preload="none" disablepictureinpicture tabindex="-1" aria-hidden="true" poster="video/imm-pc.webp"><source src="video/imm-pc.mp4" type="video/mp4"></video></span><span class="it"><span class="t">Immobiliare</span><span class="d">Vendita e affitto, con le carte controllate dallo studio</span></span><span class="st">In apertura</span></a>
      <p class="mini-n" hidden><span>Video: scene d'esempio, non sono nostri clienti</span><button type="button" class="mini-f" aria-label="Ferma i video dei riquadri"><span class="ic" aria-hidden="true"></span></button></p>
    </nav>
  </div>
</section>''')

# 5 · Sulla foto, senza blu: resta la foto a tutto schermo come oggi, ma il testo ha regole vere e la sfumatura è neutra, solo dove serve.
P[5] = ('Sulla foto, senza blu', f'''
<section class="pr e5" aria-label="Benvenuto">
  <div class="scena">
    {media('m5', 'v', 'su')}
    <div class="tx">
      <p class="fo">Geometri a Lamporecchio · dal 1985</p>
      <h1 class="ti">Dal progetto alla casa.</h1>
      <span class="filo" aria-hidden="true"></span>
      <p class="sf">Progetti, pratiche in Comune e Catasto. Presto anche l'agenzia immobiliare dello studio.</p>
      <p class="azioni-e">{chiama()}</p>
    </div>
  </div>
  {porte()}
</section>''')

eroi = '\n'.join(v[1] for v in P.values())
nomi = ''.join(f'<option value="{k}">{k} · {v[0]}</option>' for k, v in P.items())

pagina = f'''<!DOCTYPE html>
<html lang="it" data-p="1">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex">
<title>Prova · la prima schermata della home — Studio Desideri</title>
<meta name="claude:search" content="Pagina di prova con cinque impaginazioni della prima schermata della home di Studio Desideri (geometri a Lamporecchio): frontespizio, cartiglio, oggi e presto, indice, sulla foto senza blu. Si sceglie la proposta in basso; il filmato di apertura parte dentro la foto.">
<link rel="stylesheet" href="base.css">
<link rel="stylesheet" href="strade.css">
<link rel="stylesheet" href="sito.css">
<link rel="stylesheet" href="proposta.css">
<script>
/* quale proposta: ?p=1…5 (altrimenti la 1). «?film=no» salta il filmato */
(function(){{ var m=/^#p([1-5])$/.exec(location.hash)||/[?&]p=([1-5])/.exec(location.search); if(m) document.documentElement.setAttribute('data-p', m[1]); }})();
</script>
</head>
<body class="home prova">
<a class="vai" href="#corpo">Salta al contenuto</a>
<!-- Pagina di prova generata da strumenti/genera.py: non è il sito. Testata e «Chi siamo» copiate dalla prova del sito (2026-12-10-scelta). -->
{testata}
<main id="corpo">
{eroi}
{chi}
<section class="sez scuro" id="contatti"><div class="dentro"><p class="et">Contatti</p><h2 class="tit6" style="margin-top:.7rem">Chiama lo studio.</h2><p style="margin-top:1rem">Numero di telefono {DC('da confermare')}</p></div></section>
</main>
<div class="scegli" role="region" aria-label="Comandi della prova">
  <a class="sc-f" href="#" data-dir="-1" aria-label="Proposta precedente">‹</a>
  <label><span class="sr">Proposta</span><select id="sc-p">{nomi}</select></label>
  <a class="sc-f" href="#" data-dir="1" aria-label="Proposta successiva">›</a>
  <button type="button" class="sc-r" id="sc-r">Rivedi il filmato</button>
</div>
<script src="prova.js"></script>
</body>
</html>
'''
(QUI / 'prova.html').write_text(pagina)
print('scritto prova.html', len(pagina))
