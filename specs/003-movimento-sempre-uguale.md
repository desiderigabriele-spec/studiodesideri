# 003 — Il sito si muove sempre allo stesso modo, e l'icona «play»

**Worker:** implementer
**Stato:** completata

## Obiettivo

Il cliente, il 15 dicembre 2026: «riduci movimento non deve fare un cazzo, cioè il sito è quello e deve apparire così».

Quindi, nella prova del sito pubblicata (`docs/proposte/2026-12-10-scelta/`), l'impostazione del sistema «Riduci movimento» (`prefers-reduced-motion: reduce`) non deve cambiare niente:
- stesse animazioni;
- stesse transizioni;
- stesso scorrimento morbido;
- stessi video.

La pagina con e senza l'impostazione deve essere identica.

Restano, perché sono altra cosa:
- i tasti per fermare il filmato e i video (WCAG 2.2.2);
- il salto del filmato con «risparmio dati» e con `?film=no`.

In più, il cliente ha accettato l'icona «play» sul tasto «Guarda il video». Oggi quel tasto ha sempre la freccia circolare di «Rivedi il video», anche quando dice «Guarda il video».

## File da toccare

Tutti in `docs/proposte/2026-12-10-scelta/`:

- `base.css`: togliere tutta la regola `@media (prefers-reduced-motion:reduce){…}` della riga ~130, con il commento sopra.
- `sito.css`: le tre `@media (prefers-reduced-motion: no-preference){…}` (righe ~434, ~510, ~539) diventano regole normali, senza la `@media`, con lo stesso contenuto.
- `home.css`: togliere le cinque `@media (prefers-reduced-motion:reduce){…}` (righe ~173, ~233, ~323, ~336, ~438).
- `sito.js`:
  - togliere `menoMoto` (riga ~96) e usarlo come se fosse falso (riga ~186: sempre `behavior:'smooth'`);
  - cambiare l'icona del tasto `.rivedi` insieme al testo (vedi sotto).
- `strumenti/genera.py`:
  - lo script in testa che mette la classe `moto` (riga ~241) la mette sempre, senza controllare `prefers-reduced-motion`;
  - aggiungere l'icona `I_GUARDA`;
  - togliere i commenti che parlano di «riduci movimento» come motivo per cambiare qualcosa, o aggiornarli.
- Le pagine `.html` della cartella: solo rigenerandole con `python3 genera.py` dalla cartella `strumenti/`, mai a mano.

Fuori da questi file non si tocca niente: per esempio `home.js`, se esiste, solo se contiene un controllo su `prefers-reduced-motion`. Controlla con grep; se lo tocchi, dillo nel riepilogo.

## Contesto

- Elenco di tutti i punti di oggi:

  ```
  grep -rn "reduced-motion\|reducedMotion\|menoMoto" --include=*.js --include=*.css --include=*.py --include=*.html docs/proposte/2026-12-10-scelta
  ```

  Le pagine `prova-1.html`, `prova-2.html` e `prova-3.html` e le altre generate cambiano solo tramite `genera.py`.
- **Il tasto in alto.** In `genera.py` c'è `<button type="button" class="rivedi" hidden>{I_RIVEDI}<span>Rivedi il video</span></button>`. `I_RIVEDI` è creata con `ico('<path …/>')`, riga ~242: guarda la funzione `ico` per lo stile delle icone (tratto, misure).

  In `sito.js` il testo dello `<span>` diventa «Guarda il video» o «Rivedi il video» secondo la chiave `sessionStorage` `sd-film-visto` (cerca `sd-film-visto`).
- Spec precedente sullo stesso codice: `specs/002-filmato-non-parte-mac.md` (completata).

## Comportamento richiesto

1. **Nessuna differenza con «Riduci movimento».** Nessun file della cartella deve più contenere `prefers-reduced-motion`. Non conta il testo di `index.html`, che è la guida per il cliente e non ne parla.
   - Controllo: `grep -rn "reduced-motion" docs/proposte/2026-12-10-scelta` vuoto, tolto `index.html` se ne parla.
   - Le animazioni che oggi partono solo con `no-preference` partono sempre:
     - la cornice della tavola che si disegna;
     - il tasto in alto che compare sfumando;
     - la freccia di «Scorri».
2. **Icona «play».**
   - Una nuova costante `I_GUARDA` in `genera.py`, con lo stesso stile delle altre icone: un triangolo che punta a destra, solo contorno o pieno come le altre icone piene, centrato nel quadrato di 24.
   - Nella pagina il tasto contiene tutte e due le icone, con un attributo che le distingue (per esempio `data-ico="guarda"` e `data-ico="rivedi"`). Si vede solo quella giusta:
     - «Guarda il video»: icona play;
     - «Rivedi il video»: freccia circolare.
   - Il cambio lo fa `sito.js` nello stesso punto in cui cambia il testo (attributo `hidden` sull'icona che non serve, oppure una classe sul tasto con la regola in `sito.css`).
   - Le icone restano decorative (`aria-hidden="true"`), come oggi.
3. **Commenti** in italiano semplice, senza nominare l'intelligenza artificiale né come è fatto il sito. Dove serve, scrivi: «stesso movimento per tutti, scelta del cliente del 15 dicembre 2026».

## Criteri di accettazione

- [ ] `grep -rn "prefers-reduced-motion\|reducedMotion\|menoMoto" docs/proposte/2026-12-10-scelta --include=*.js --include=*.css --include=*.py --include=*.html` è vuoto.
- [ ] **Prova Playwright** (Node, `require('playwright')`), su `file://.../home.html`, `immobiliare.html` e `progettazione.html`, a 390×844 e 1440×900, una volta con `reducedMotion: 'reduce'` e una con `'no-preference'`. Per ogni coppia:
  - stesse classi su `<html>` dopo 0,5 s (`moto`, `intro-on`);
  - stesso `getComputedStyle` (`animation-name`, `transition-duration`) su `.rivedi`, `.scorri svg`, la cornice della tavola e `html` (`scroll-behavior`);
  - nessun errore JS;
  - nessuno scorrimento di lato.
- [ ] Su `home.html?film=no`, a 1440 e 390:
  - il tasto in alto dice «Guarda il video» e si vede l'icona play (l'altra no);
  - dopo il clic il filmato va in fondo (al massimo 15 s di attesa), poi il tasto dice «Rivedi il video» e si vede la freccia circolare (la play no).
- [ ] Tasti di almeno 44 px.
- [ ] Una schermata del tasto con l'icona play a 390 e una a 1440, in `/tmp/claude-0/s/743579053723/scratchpad/w003/`.
- [ ] `git diff --stat` tocca solo i file elencati, più le pagine rigenerate. Le pagine rigenerate cambiano solo nello script `moto` e nel tasto `.rivedi`.

## Test richiesti

Lo script Playwright descritto sopra, in `/tmp/claude-0/s/743579053723/scratchpad/w003/`.

Nel riepilogo metti l'esito di ogni controllo e i percorsi completi delle schermate.

## Fuori perimetro

- Non cambiare la logica di partenza del filmato (spec 002).
- Non togliere i tasti per fermare filmato e video.
- Non toccare le altre cartelle di `docs/proposte/`.
- Niente git.

## Esito della review (15 dicembre 2026)

Passata: nessun `prefers-reduced-motion` nella cartella, stesse classi e stesse animazioni con e senza «Riduci movimento», icona play su «Guarda il video» e freccia su «Rivedi il video». Resta un commento vecchio in `strade.css` (riga ~129), senza effetto.
