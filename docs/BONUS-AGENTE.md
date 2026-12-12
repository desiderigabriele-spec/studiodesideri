# Il controllo dei bonus

La Tav. 04 della pagina Progettazione («Quanto risparmi con i lavori?») legge i bonus da un solo file:
`docs/proposte/2026-12-10-scelta/strumenti/bonus.json`.

## Cosa succede da solo, senza nessuno

- Ogni periodo ha una data «fino». Il giorno dopo quella data il periodo sparisce dalla pagina (lo fa il browser di chi legge).
- Un bonus che non ha più periodi validi sparisce del tutto.

## Cosa fa il controllo programmato

Un'attività programmata parte ogni lunedì mattina, e ogni mattina dal 15 dicembre al 31 gennaio (quando esce la legge di bilancio). Fa questo:

1. Legge le fonti ufficiali: Agenzia delle Entrate (pagine dei bonus casa, risparmio energetico, sismabonus, bonus mobili, «La misura della detrazione»), Camera dei deputati (dossier sulla tassazione degli immobili), Gazzetta Ufficiale e Normattiva per le leggi nuove.
2. Confronta con `bonus.json`: percentuali, limiti di spesa, numero di rate, anni, bonus nuovi che riguardano la casa.
3. Se non cambia niente: non tocca nulla e non apre niente.
4. Se cambia qualcosa: aggiorna `bonus.json` (e la data «controllato»), rigenera le pagine con `python3 genera.py`, e apre una richiesta di modifica (pull request) **senza unirla**. Nella descrizione scrive in italiano semplice cosa cambia, con il link e la frase copiata dalla fonte.
5. La modifica va online solo dopo che **il geometra** l'ha letta e approvata.

## Regole che il controllo deve rispettare

- Ogni numero ha la sua fonte ufficiale, letta davvero. Se una fonte non si apre, non cambia quel numero: lo scrive nella richiesta.
- Niente leggi non ancora in vigore (disegni di legge, bozze, annunci): si aspetta la Gazzetta Ufficiale.
- Un bonus nuovo entra solo se riguarda lavori sulla casa che lo studio segue (ristrutturazione, risparmio energetico, antisismica, arredo legato alla ristrutturazione, barriere architettoniche). Gli altri si segnalano nella richiesta, senza metterli nella pagina.
- Nei testi della pagina non si parla mai di come è fatto il sito né di chi l'aggiorna.
- Parole vietate dal tono del sito (STRATEGIA §6): «garantito», «senza pensieri», «soluzioni», ecc.
- Non si toccano altre parti del sito.

## Come si approva

Ti arriva una notifica sul telefono. Apri la richiesta su GitHub, la leggi con il geometra e:
- se va bene: «Merge pull request» (oppure scrivi a Claude «unisci la richiesta dei bonus»);
- se non va bene: la chiudi, o scrivi un commento con cosa non torna.
