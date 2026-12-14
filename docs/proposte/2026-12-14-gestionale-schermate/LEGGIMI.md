# Il gestionale, le schermate una per una

Otto pagine, una per schermata, ognuna su computer e su telefono. La veste di partenza è la C; i bottoni in alto fanno vedere anche la A e la B. Tutti i dati sono di esempio.

| Schermata | Sorgente | Pagina pubblicata |
|---|---|---|
| 1 · Oggi | `s/01-oggi.js` | https://claude.ai/artifact/9NtZg3DWi185MRxXn4GdW3 |
| 2 · Agenda | `s/02-agenda.js` | https://claude.ai/artifact/XwyWJurjyMKqgrzonKqBb3 |
| 3 · Pratiche | `s/03-pratiche.js` | https://claude.ai/artifact/KkYijW4Cmy1zAZt3Sjdarm |
| 4 · Persone | `s/04-persone.js` | https://claude.ai/artifact/DStMoF4vVmBunLFAMFcoKX |
| 5 · Immobili e incarichi | `s/05-immobili.js` | https://claude.ai/artifact/ADd8LssdffhZrzTVVHD3ge |
| 6 · Ore e soldi | `s/06-soldi.js` | https://claude.ai/artifact/HgangxzjxAx2FcoNeiudbD |
| 7 · Zone e mercato | `s/07-zone.js` | https://claude.ai/artifact/9qXVcFZbJDT6z6e4wWJCaW |
| 8 · Report | `s/08-report.js` | https://claude.ai/artifact/L51cK8cZC7JL1Y7FiW6yzn |

## Come si rifanno le pagine

`sh costruisci.sh` crea una cartella per schermata (`01-oggi/`, …) con `index.html`, `kit.css` e `kit.js`. Le cartelle costruite non stanno nel repository.

- `kit.css`: gli stili comuni e le tre vesti.
- `kit.js`: i pezzi comuni (barra di lato, riquadri, tabelle, cartellini) e la pagina.
- `elenco.txt`: titolo e descrizione di ogni pagina.

## Controlli fatti

A 390 e a 1440 px, nelle tre vesti: nessun errore, nessuno scorrimento di lato della pagina, bottoni di almeno 44 px, niente che esce dai riquadri. Sul telefono la schermata «da computer» si scorre di lato dentro il suo riquadro. Guardate a occhio: tutte le schermate nella veste C; la B solo sul Report; la A no.
