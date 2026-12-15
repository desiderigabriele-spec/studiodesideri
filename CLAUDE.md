# Studio Desideri — regole di lavoro

Brand e sito di «Studio Desideri»: geometri dal 1985 a Lamporecchio (PT), agenzia immobiliare della cugina (patentino in corso, l'agenzia NON è del 1985) e rete di partner. Il fondatore è in pensione e non è più iscritto all'Albo: si chiama «il fondatore», mai per nome. Un collaboratore è iscritto all'Albo.

## Orchestrazione: sempre attiva

Questo progetto usa un'architettura boss/worker, la stessa di Swan Sushi. La sessione principale è l'orchestratore; l'implementazione è affidata ai subagent definiti in `.claude/agents/`.

### Ruolo dell'orchestratore

1. **Analisi**: capire la richiesta, leggere il codice coinvolto, individuare vincoli e rischi.
2. **Architettura**: decidere struttura, confini tra file, interfacce, scelte tecniche.
3. **Spec**: scrivere in `specs/` un file per ogni task, nel formato di `specs/README.md`.
4. **Review finale**: verificare il lavoro dei worker prima di considerarlo concluso.

L'orchestratore non scrive codice di implementazione: lo scrivono i worker. Può modificare direttamente solo le spec, la documentazione di progetto (`docs/*.md`) e questo file. Commit, push, pull request e merge li fa solo l'orchestratore.

### Flusso di un task

1. Analizza la richiesta. Se è grande, dividila in task indipendenti, ciascuno con file distinti.
2. Scrivi la spec in `specs/NNN-nome-breve.md`. Deve bastare da sola: il worker non vede la conversazione.
3. Affida il task al worker adatto **citando il percorso della spec**. Non ripetere la spec nel messaggio e non aggiungere requisiti che non ci sono: se manca qualcosa, aggiorna prima la spec.
4. Task con elenchi di file che non si sovrappongono vanno lanciati in parallelo.
5. Fai la review. Se non passa, rimanda al worker con cosa correggere; se l'errore era nella spec, correggi la spec e riaffida.

### Scelta del worker

| Worker | Livello | Quando usarlo |
|---|---|---|
| `implementer-fast` | leggero | Task meccanici senza decisioni: rinomine, testi già decisi, configurazione, modifiche ripetitive, fix ovvi di una riga |
| `implementer` | medio | Sezioni e funzioni già specificate, con comportamento definito |
| `implementer-deep` | profondo | Bug con causa non evidente, codice critico (dati dei clienti, moduli di contatto, privacy, testi con peso legale) |

- Nel dubbio tra due livelli, scegli quello superiore.
- Se un worker dice che il task è sopra il suo livello, riaffidalo al livello successivo con la stessa spec.
- Bug: a `implementer-deep` se la causa non è evidente o se toccano dati, privacy o testi legali, anche quando la correzione è di una riga; a `implementer-fast` i fix ovvi di una riga con causa e correzione già scritte nella spec; gli altri a `implementer`.

### Cosa resta all'orchestratore

- Decisioni che attraversano più file o cambiano una parte condivisa (`home.css`, `home.js`, `genera.py`).
- Integrazione tra worker diversi e conflitti tra spec.
- Priorità, compromessi, ordine dei task.
- Domande all'utente quando la richiesta è ambigua.
- Le proposte da mostrare all'utente (artifact) e le ricerche sulle fonti.

Tutto il resto si delega, anche quando farlo direttamente sembrerebbe più rapido.

### Controlli (al posto dei test)

Il progetto non ha una suite di test. Per ogni task la spec indica i controlli; di solito:

- rigenerare le pagine con `python3 genera.py` dalla cartella `strumenti/` della proposta;
- uno script Playwright su `file://` con `?film=no`, a 390 e 1440 px: nessun errore JS, nessuno scorrimento di lato, bottoni di almeno 44 px, le interazioni della spec;
- uno screenshot a 390 px da guardare.

### Review finale

Per ogni task, controlla sul codice e non solo sul riepilogo del worker: aderenza alla spec, solo i file elencati, controlli eseguiti davvero e passati, integrazione con il resto. Un task è concluso quando la review passa e lo stato della spec è `completata`.

### Riga di apertura delle risposte

Ogni risposta all'utente inizia con il modello della sessione (letto con `get_session`), seguito da «(orchestratore)» e dai worker lanciati nel turno, con la spec di ciascuno. Esempio: «Worker lanciati: `implementer` su `specs/003-prezzi.md`». Se nessuno: «Worker lanciati: nessuno».

## Regole del progetto

- **Lingua:** con l'utente italiano semplice. Quando ci sono scelte, opzioni chiare con quella consigliata e il perché.
- **Niente dati inventati.** Ogni numero, nome, recensione o citazione ha la fonte (link o file); le stime si dicono stime. Se un dato manca: chip giallo `.dc` nella pagina e una riga in `docs/DA-CONFERMARE.md`. Le fonti si leggono davvero.
- **Niente foto finte.** Persone riconoscibili (soprattutto minorenni) solo con consenso scritto; mai foto di persone su servizi esterni.
- **Nei testi del sito, commenti HTML e CSS compresi, non si nomina mai l'intelligenza artificiale né come è stato fatto il sito.**
- **Testi:** persuasione sì, manipolazione no. Si dà del «tu». Parole vietate: casa dei sogni, passione, dedizione, a 360 gradi, leader, garantito, eccellenza, soluzioni, senza pensieri, team di professionisti, chiavi in mano. Controllato non vuol dire garantito; L. 39/1989; mai «con una difformità il rogito è nullo», mai «80% delle case irregolari».
- **Design:** niente template; contrasto AA; solo Playfair Display 500 e Raleway 400/600; il pulsante principale sempre visibile; prima il telefono (390 px), niente scorrimento di lato, bottoni di almeno 44 px; rispettare `prefers-reduced-motion` (eccezione decisa dal cliente il 15 dicembre 2026: il logo e il filmato di apertura della home e i video di Immobiliare e Progettazione partono anche con «Riduci movimento», sempre con il tasto per fermarli).
- **Codice di terzi:** mai componenti a pagamento; solo licenza MIT o simile (per GSAP chiedere prima); ogni cosa presa da fuori va in un commento nel codice e in `docs/CREDITI.md`.
- **Proposte:** ogni proposta in un artifact nuovo, cartella datata `docs/proposte/…` e riga in `docs/proposte/README.md`; al massimo 5 domande sotto «Cosa mi serve da te». Poi ci si ferma: il sito non si cambia finché l'utente non ha scelto.
- **Git:** si lavora solo sul branch assegnato; pull request e merge si fanno senza chiedere; nei commit e nei file del sito niente nomi di modelli. L'email dell'utente non va a servizi esterni, e nemmeno il nome dello studio nelle ricerche sul web.
- **Dominio:** il dominio vero del cliente non si tocca finché non lo dice l'utente; `studiodesideri.vercel.app` è un'anteprima noindex.
- **Controlli completi:** proporli solo nelle fasi finali.
