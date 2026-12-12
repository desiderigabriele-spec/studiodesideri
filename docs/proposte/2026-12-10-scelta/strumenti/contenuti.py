"""Contenuti comuni delle due parti (Immobiliare e Progettazione), ripresi dalla proposta «Due strade» del 9 dicembre."""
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
      <svg viewBox="0 0 340 250" role="img" aria-label="Disegno di esempio: la pianta nei documenti e la casa vera, una sopra l'altra. Un muro è in un punto diverso e c'è una veranda che nei documenti non c'è.">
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
          <label for="v">Sovrapponi i documenti alla casa</label>
          <input id="v" type="range" min="0" max="100" value="100" aria-describedby="vcapi">
          <div class="capi" id="vcapi"><span>Solo i documenti</span><span>Documenti e casa insieme</span></div>
        </div>
        <div class="legenda">
          <span class="g"><i></i>Giallo tratteggiato: nei documenti c'è, nella casa no.</span>
          <span><i></i>Rosso: nella casa c'è, nei documenti no.</span>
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
  <h2 class="tit6" style="margin-top:.7rem">Vendere o comprare casa, con lo studio tecnico accanto.</h2>
  <p class="intro" style="margin-top:.9rem">L'agenzia dello studio. Se vuoi, i geometri ti aiutano anche con la documentazione della casa.</p>
  <nav class="stanze" aria-label="Le due situazioni">
    <a href="#i-vendo"><span class="l">A</span><span class="nome">Vendo una casa</span><span class="giu">Come funziona</span></a>
    <a href="#i-compro"><span class="l">B</span><span class="nome">Compro una casa</span><span class="giu">Cosa controlliamo</span></a>
  </nav>
  <p class="nota-p" style="margin-top:.8rem"><span class="dc">affitto per i proprietari: come funziona</span></p>
</div></section>

<section class="sez chiaro"><div class="dentro">
  <p class="et">La differenza</p>
  <h3 class="tit5" style="margin-top:.6rem;max-width:20em">La scheda di controllo, se la vuoi.</h3>
  <p style="margin-top:.8rem;max-width:34em;color:var(--sec)">Se vendi, i geometri dello studio guardano la documentazione e scrivono cosa hanno controllato, cosa c'è da sistemare e cosa no. Chi compra la legge prima di firmare.</p>
  {SCHEDA}
  <div class="ponte"><p>La scheda la fanno i geometri dello studio, nella Progettazione.</p><a href="#progettazione" data-vai="pro">Vai alla Progettazione</a></div>
</div></section>

<section class="sez"><div class="dentro">
  <p class="et">Case in vendita</p>
  <h3 class="tit5" style="margin-top:.6rem">Le case con la scheda hanno il bollino.</h3>
  <ul class="case">
    <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span> · <span class="dc">classe energetica e indici APE</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
    <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span> · <span class="dc">classe energetica e indici APE</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
    <li class="casa"><div class="foto">Qui la foto vera della casa</div><div class="dati"><span class="tit4"><span class="dc">Comune</span></span><span><span class="dc">m²</span> · <span class="dc">prezzo</span> · <span class="dc">classe energetica e indici APE</span></span><span class="bollino"><span class="segno"></span>Scheda di controllo allegata</span></div></li>
  </ul>
  <p class="nota-p" style="margin-top:1rem"><span class="dc">primi annunci veri, con la loro scheda</span></p>
</div></section>

<section class="sez chiaro"><div class="dentro due-col">
  <div id="i-vendo">
    <p class="et">A · Vendo</p>
    <h3 class="tit5" style="margin-top:.6rem">La documentazione prima dell'annuncio, se vuoi.</h3>
    <ol class="passi" style="display:block;border-top:0">
      <li><span class="n">01</span><span class="nome">La telefonata</span>Ci dici dov'è la casa e cosa sai della sua documentazione.</li>
      <li><span class="n">02</span><span class="nome">La documentazione, se vuoi</span>Il geometra guarda la documentazione e la casa, e ti dà la scheda. Se non ti serve, si salta.</li>
      <li><span class="n">03</span><span class="nome">Il prezzo e l'annuncio</span>Con la scheda allegata, chi compra sa già cosa è stato controllato e cosa no.</li>
      <li><span class="n">04</span><span class="nome">Visite e rogito</span>Ti accompagniamo fino dal notaio.<span class="chi"><span class="dc">passi da confermare</span></span></li>
    </ol>
  </div>
  <div id="i-compro">
    <p class="et">B · Compro</p>
    <h3 class="tit5" style="margin-top:.6rem">Prima di firmare, puoi sapere cosa è stato controllato.</h3>
    <ul class="elenco" style="display:block">
      <li><span class="l">1</span><span class="nome">La scheda della casa</span><span class="d">Se la casa ha il bollino, c'è già.</span></li>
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
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Geometra</span><span class="nome"><span class="dc">nome</span></span>Controlla la documentazione e firma la scheda. <span class="dc">numero d'Albo</span></span></li>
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
  <p class="intro" style="margin-top:.9rem">Lo studio dei geometri. Disegniamo la casa nuova e mettiamo in regola la documentazione di quella che c'è.</p>
  <nav class="stanze" aria-label="Le due situazioni">
    <a href="#p-carte"><span class="l">C</span><span class="nome">Sistemo la documentazione</span><span class="giu">Cosa controlliamo</span></a>
    <a href="#p-costruisco"><span class="l">D</span><span class="nome">Costruisco o ristrutturo</span><span class="giu">Come lavoriamo</span></a>
  </nav>
</div></section>

<section class="sez scuro" id="p-carte"><div class="dentro">
  <p class="et">C · La documentazione</p>
  <h3 class="tit5" style="margin-top:.6rem;max-width:20em">Mettiamo i documenti sopra la casa vera.</h3>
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
    <li><span class="n">04</span><span class="nome">I lavori e il Catasto</span>Seguiamo il cantiere e aggiorniamo la documentazione.<span class="chi"><span class="dc">passi da confermare</span></span></li>
  </ol>
  <div class="due">
    <div><h4>Dipende da noi</h4><ul><li><span>Sopralluogo</span><span class="dc">giorni</span></li><li><span>Progetto</span><span class="dc">settimane</span></li></ul></div>
    <div><h4>Dipende dagli uffici</h4><ul><li><span>Risposta del Comune</span><span class="dc">tempi di legge</span></li><li><span>Catasto</span><span class="dc">giorni</span></li></ul></div>
  </div>
</div></section>

<section class="sez"><div class="dentro">
  <p class="et">Quello che facciamo</p>
  <h3 class="tit5" style="margin-top:.6rem">La documentazione e il progetto della casa: ecco cosa facciamo.</h3>
  <ul class="elenco">
    <li><span class="l">1</span><span class="nome">Case nuove</span><span class="d">Dal disegno al permesso.</span></li>
    <li><span class="l">2</span><span class="nome">Ristrutturazioni</span><span class="d">Progetto e pratiche in Comune.</span></li>
    <li><span class="l">3</span><span class="nome">Catasto</span><span class="d">Planimetrie, accatastamenti, volture.</span></li>
    <li><span class="l">4</span><span class="nome">Documentazione in regola</span><span class="d">Controllo prima di vendere o di comprare.</span></li>
    <li><span class="l">5</span><span class="nome">Successioni, rilievi, stime</span><span class="d"><span class="dc">da confermare</span></span></li>
    <li><span class="l">6</span><span class="nome">Cantiere e sicurezza</span><span class="d"><span class="dc">da confermare</span></span></li>
  </ul>
  <ul class="chi">
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Geometra</span><span class="nome"><span class="dc">nome</span></span>Firma i progetti e le pratiche. <span class="dc">numero d'Albo</span></span></li>
    <li><span class="foto">foto vera, con consenso</span><span><span class="ruolo">Il fondatore</span>Ha aperto lo studio nel 1985.</span></li>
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
      <ul><li>Sistemo la documentazione della casa</li><li>Costruisco o ristrutturo</li><li>Catasto e successioni</li></ul><span class="vai">Entra nella Progettazione</span></a>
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
<footer class="pie"><div class="dentro"><span>Studio Desideri · Lamporecchio (PT) <span class="dc">indirizzo, partita IVA, Albo, iscrizione REA dell'agenzia</span></span><span>Privacy · Cookie</span></div></footer>'''

