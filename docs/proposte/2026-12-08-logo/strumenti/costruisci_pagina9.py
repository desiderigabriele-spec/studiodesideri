import json, re
m = open('modello8.html').read()
head = m[:m.index('<body>')]
head = head.replace('<title>Studio Desideri · logo, la tua scelta senza effetto sigaretta</title>', '<title>Studio Desideri · logo, i colori della ricerca</title>')
head = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Logo di uno studio di geometri e immobiliare: tre colori scelti con una ricerca sulla psicologia del colore (blu, terracotta, verde) con fonti scientifiche, varianti della riga sotto con real estate e partner, frasi di accompagnamento e uno strumento per provare le combinazioni.">', head)
head = head.replace('</style>', """.fonti{font-size:.875rem;color:var(--grigio);padding-left:1.1rem}
.fonti li{margin-bottom:.5rem}
.fonti a{color:var(--mattone);word-break:break-word}
main ul{padding-left:1.1rem;max-width:44rem}
main ul li{margin-bottom:.6rem}
.top3{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(17rem,1fr));margin:1rem 0}
.top3 article{border:1px solid var(--riga);background:#fff;padding:1rem}
.top3 .pos{font-size:.75rem;font-weight:700;letter-spacing:.12em;color:var(--mattone);text-transform:uppercase}
.top3 h3{margin:.25rem 0 .5rem;color:var(--inchiostro)}
.camp{display:flex;gap:.4rem;margin:.5rem 0}
.camp span{width:2.5rem;height:2.5rem;border-radius:.3rem;border:1px solid rgba(0,0,0,.12)}
.avviso{background:#FFF6D6;border-left:4px solid #E0B400;padding:.75rem 1rem;margin:1rem 0}
</style>""")
S = json.load(open('out9/scelte.json'))
R = {'gre': ("La tua scelta.", "Dice le due cose che fate in casa. Consigliata.", 'si'),
     'grep': ("Col punto.", "Più pulita, stessa sostanza.", ''),
     'prog': ("«Progetti» al posto di «geometri».", "Più larga: comprende anche il lavoro di architetti e imprese. Ma «geometri» dice chi siete e ha un albo; «progetti» no.", ''),
     'tec': ("Servizi tecnici.", "Comprende geometri e rete, ma è lunga e un po' fredda.", ''),
     'repart': ("Real estate e partner.", "Mette avanti la rete, ma perde la parola «geometri», che è il vostro mestiere dal 1985.", ''),
     'partner': ("Tutte e tre.", "La più completa, ma con tre parole le lettere diventano più piccole.", ''),
     'gi': ("Tutto italiano.", "Come prima, per confronto.", '')}
righe = ''.join(f'<figure class="{c}"><img src="img/g9/riga-{k}.svg" alt="Logo con la riga «{S["righe"][k]}»" loading="lazy"><figcaption><b>{S["righe"][k]}</b><br>{a} {b}</figcaption></figure>' for k, (a, b, c) in R.items())
FR = {'rif': "Dice il vantaggio della rete senza promettere servizi che non sono vostri. Consigliata.",
      'carta': "Corta e concreta: dalle pratiche del geometra alle chiavi di casa.",
      'rete': "Dice chiaramente che c'è una rete, ma è lunga."}
frasi = ''.join(f'<figure class="{"si" if k == "rif" else ""}"><img src="img/g9/frase-{k}.svg" alt="Logo con la frase «{S["frasi"][k]}»" loading="lazy"><figcaption><b>«{S["frasi"][k]}»</b><br>{v}</figcaption></figure>' for k, v in FR.items())
body = open('corpo9.html').read().replace('RIGHE', righe).replace('FRASI', frasi).replace('SCELTE', json.dumps(S, ensure_ascii=False))
open('modello9.html', 'w').write(head + body)
print('ok')
