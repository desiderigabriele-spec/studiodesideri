/* Dati della guida: regole usate, cose lasciate fuori, confronto.
   Ogni regola: [titolo, spiegazione, fonte con link]. Le fonti sono state lette il 9 dicembre 2026;
   il dettaglio (campione, limiti, repliche) è in docs/ricerca/06-struttura/. */
window.GUIDA={
regole:[
 ['Scheletro normale, contenuto unico.',
  'Le pagine fatte come la gente se le aspetta piacciono di più al primo sguardo. Per questo testata, scorrimento e pulsante sono dove li cerchi. La parte unica sta dentro: la pianta, il cartiglio, il metro.',
  'Tuch e altri, 2012 (<a href="https://www.sciencedirect.com/science/article/abs/pii/S1071581912001127">studio</a>). Misura il giudizio estetico su schermate, non le telefonate.'],
 ['L\'essenziale nelle prime due schermate.',
  'Chi siamo, cosa facciamo, per chi, e come chiamare. È lì che va quasi tutta l\'attenzione.',
  'Nielsen Norman Group, 2018 (<a href="https://www.nngroup.com/articles/scrolling-and-attention/">articolo</a>): 57% del tempo nella prima schermata, 74% nelle prime due. Dati presi su computer, non su telefono.'],
 ['Titoli che dicono la cosa, testi corti, niente vanto.',
  'La maggior parte delle persone scorre e non legge. Il tono da pubblicità rallenta e toglie fiducia.',
  'Nielsen, 1997 (<a href="https://www.nngroup.com/articles/how-users-read-on-the-web/">articolo</a>): il 79% scorre la pagina; il testo scritto in modo oggettivo è risultato più usabile del 27%. Studio vecchio e piccolo, ma mai smentito.'],
 ['Mostrare il lavoro vero. E subito dopo il risultato.',
  'Vedere cosa viene fatto aumenta il valore percepito. Ma solo se alla fine c\'è un risultato buono: altrimenti peggiora. Per questo dopo il controllo c\'è sempre la scheda.',
  'Buell e Norton, 2011 (<a href="https://pubsonline.informs.org/doi/10.1287/mnsc.1110.1376">studio</a>). Fatto su siti di ricerca voli e incontri, non su professionisti.'],
 ['Dire anche cosa NON si controlla.',
  'Un messaggio che dice anche i limiti è più creduto. Funziona se i limiti sono pochi, detti da soli e dopo aver mostrato cosa si sa fare. Ho aggiunto, per ogni limite, chi lo può controllare.',
  'Eisend, 2006 (<a href="https://www.sciencedirect.com/science/article/abs/pii/S0167811606000267">analisi di più studi</a>). Riguarda la pubblicità in generale.'],
 ['Tempi detti, spiegati, e solo se li rispettiamo.',
  'Sapere quanto si aspetta e perché rende l\'attesa più sopportabile. Una promessa di tempo non mantenuta fa peggio di nessuna promessa. Per questo i tempi sono divisi: cosa dipende da noi, cosa dagli uffici.',
  'Hui e Tse, 1996 (<a href="https://journals.sagepub.com/doi/10.1177/002224299606000206">riassunto</a>); Kumar e altri, 1997 (<a href="https://pubsonline.informs.org/doi/10.1287/mksc.16.4.295">riassunto</a>). Di tutti e due ho letto solo il riassunto ufficiale.'],
 ['Un bivio largo, con le parole della persona, più «non lo so».',
  'Quattro scelte non sono troppe: l\'idea che «meno scelte vendono di più» non ha retto ai controlli. Conta che ogni voce sia chiara.',
  'Scheibehenne e altri, 2010 (<a href="https://academic.oup.com/jcr/article-abstract/37/3/409/1827647">analisi di 50 esperimenti</a>): effetto medio quasi zero.'],
 ['Conflitto di interessi: non basta dirlo, servono regole.',
  'Chi controlla la casa e poi la vende ha due interessi. Dichiararlo e basta può perfino aumentare la pressione su chi ascolta.',
  'Sah, Loewenstein e Cain, 2013 (<a href="https://www.cmu.edu/dietrich/sds/docs/loewenstein/BurdenDisclosure.pdf">studio</a>). Esperimenti di laboratorio con piccole somme.'],
 ['Segni di realtà che si possono controllare.',
  'Indirizzo, telefono, nome e numero d\'Albo del geometra, persone con nome. Sono le cose che fanno credere a un sito.',
  'Fogg, Università di Stanford, 2002 (<a href="https://credibility.stanford.edu/guidelines/index.html">linee guida</a>).'],
 ['Frasi brevi, parole di tutti i giorni, «tu».',
  'Una cosa per frase, mai oltre 20-25 parole. Le parole tecniche (catasto, conformità) si spiegano la prima volta.',
  'Direttiva sulla semplificazione del linguaggio, 8 maggio 2002 (<a href="https://www.altalex.com/documents/news/2002/06/26/semplificazione-del-linguaggio-dei-testi-amministrativi">testo</a>). È una regola per gli uffici pubblici: una buona abitudine, non una soglia provata.'],
 ['I pulsanti dicono cosa succede.',
  '«Chiama lo studio», «Scrivi su WhatsApp». Mai «Scopri di più» o «Inizia»: chi li tocca non sa cosa aspettarsi.',
  'Nielsen Norman Group, 2019 (<a href="https://www.nngroup.com/articles/better-link-labels/">articolo</a>). Osservazioni su poche persone.'],
 ['Contatto sempre vicino, e una chiusura che dice cosa succede dopo.',
  'Qui non c\'è uno studio preciso: è buon senso, appoggiato alla regola 2. Chi ha già deciso non deve scorrere per trovare il numero.',
  'Ragionamento mio. Da controllare contando telefonate e messaggi.']
],
fuori:[
 ['«Hai 50 millisecondi per convincere.»','Lo studio misura solo un giudizio di bellezza su schermate, con poche decine di studenti. Non dice che la gente resta o se ne va.','<a href="https://www.tandfonline.com/doi/abs/10.1080/01449290500330448">Lindgaard e altri, 2006</a>'],
 ['«Scrivi in negativo: la paura di perdere pesa il doppio.»','Su 93 studi, dire «cosa perdi» non convince più di dire «cosa guadagni». La paura vera e propria, invece, in media un po\' funziona: non usarla è una scelta nostra, di correttezza, non una prova che non serva.','<a href="https://pubmed.ncbi.nlm.nih.gov/17934940/">O\'Keefe e Jensen, 2007</a> (solo riassunto); <a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC5789790/">Tannenbaum e altri, 2015</a>'],
 ['«Fai fare un piccolo sì, poi arriva quello grande.»','È il «piede nella porta». L\'effetto è debole e una replica del 2013 non l\'ha ritrovato. Le tre domande della proposta 2 servono a risparmiare fatica, non a impegnare la persona.','<a href="https://journals.sagepub.com/doi/10.1177/0033294119872208">Gamian-Wilk e Dolinski, 2020</a>'],
 ['«La barra di avanzamento trattiene le persone.»','Nei questionari online non riduce gli abbandoni; se parte lenta li aumenta. Il «2 di 3» nelle proposte è solo un\'informazione.','<a href="https://journals.sagepub.com/doi/10.1177/0894439313497468">Villar e altri, 2013</a>'],
 ['«Persone come te hanno scelto…»','La replica dello studio più famoso ha trovato il contrario.','<a href="https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0104086">Bohner e Schlüter, 2014</a>'],
 ['«Le foto di persone aumentano la fiducia.»','Gli studi non trovano un effetto sicuro. Le foto vere servono a far vedere che c\'è qualcuno, non a convincere. Per questo i ritratti sono riquadri vuoti finché non ci sono quelli veri.','<a href="https://dl.acm.org/doi/10.1145/642611.642634">Riegelsberger e altri, 2003</a> (solo riassunto)'],
 ['«Segui AIDA» e «agita il problema».','Sono formule di mestiere, senza dati. Una rassegna di oltre 250 lavori trova poco sostegno alle sequenze fisse.','<a href="https://journals.sagepub.com/doi/10.1177/002224299906300103">Vakratsas e Ambler, 1999</a> (solo riassunto)'],
 ['«Il messaggio WhatsApp già scritto aumenta i contatti.»','Non ho trovato nessun dato serio. Lo propongo lo stesso, ma come comodità: chi scrive non parte dal foglio bianco. Va provato e contato.','<a href="https://faq.whatsapp.com/5913398998672934">Guida di WhatsApp</a>: spiega solo come si fa']
],
/* giudizi miei, da 1 a 3 */
conf:[
 ['Si riconosce a logo coperto',3,1,3],
 ['Si capisce in 5 secondi',2,3,2],
 ['Porta in fretta al contatto',2,3,1],
 ['Scioglie i dubbi',3,3,2],
 ['Corta sul telefono',1,2,2],
 ['Poco lavoro per tenerla aggiornata',3,2,1]
]
};
