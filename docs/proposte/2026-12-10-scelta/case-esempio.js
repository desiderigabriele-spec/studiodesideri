/* Studio Desideri · prova (10 dicembre 2026). Case d'ESEMPIO, FINTE: servono solo a provare il menu e i filtri.
   Prezzi e metrature scelti da me, vicini agli annunci di Lamporecchio su idealista.it; le zone (Lamporecchio, Mastromarco,
   Giugnano, Vinci) compaiono negli stessi annunci. Sul sito vero questo elenco arriva dagli annunci dell'agenzia. */
window.CASE=[
  {id:1,c:'vendita',tipo:'terra',zona:'Lamporecchio',comune:'Lamporecchio',prezzo:189000,mq:130,locali:4,bagni:2,stato:'buono',piano:'',car:['garage'],classe:'EG',pianta:1,scheda:1,giorni:3},
  {id:2,c:'vendita',tipo:'app',zona:'Lamporecchio',comune:'Lamporecchio',prezzo:155000,mq:95,locali:4,bagni:1,stato:'buono',piano:'mezzo',car:['ascensore','terrazzo','cantina'],classe:'CD',pianta:1,scheda:1,giorni:9},
  {id:3,c:'vendita',tipo:'casale',zona:'Giugnano',comune:'Lamporecchio',prezzo:340000,mq:220,locali:7,bagni:2,stato:'ristr',piano:'',car:['giardino'],classe:'EG',pianta:0,scheda:0,giorni:14},
  {id:4,c:'vendita',tipo:'indip',zona:'Vinci',comune:'Vinci',prezzo:295000,mq:160,locali:6,bagni:2,stato:'buono',piano:'',car:['giardino','garage','piscina'],classe:'CD',pianta:1,scheda:1,giorni:20},
  {id:5,c:'vendita',tipo:'app',zona:'Mastromarco',comune:'Lamporecchio',prezzo:118000,mq:70,locali:3,bagni:1,stato:'buono',piano:'terra',car:['giardino'],classe:'EG',pianta:1,scheda:1,giorni:31},
  {id:6,c:'affitto',tipo:'app',zona:'Lamporecchio',comune:'Lamporecchio',prezzo:650,mq:80,locali:3,bagni:1,stato:'buono',piano:'ultimo',car:['arredato','terrazzo'],classe:'CD',pianta:1,scheda:1,giorni:5},
  {id:7,c:'affitto',tipo:'terra',zona:'Mastromarco',comune:'Lamporecchio',prezzo:850,mq:110,locali:4,bagni:2,stato:'nuovo',piano:'',car:['garage','giardino'],classe:'AB',pianta:1,scheda:1,giorni:12}
];
/* le zone dove ci sono case, con quante: solo queste si possono scegliere, le altre non compaiono */
window.ZONE=function(contratto){
  var n={}; window.CASE.forEach(function(h){ if(h.c===contratto) n[h.zona]=(n[h.zona]||0)+1; });
  return Object.keys(n).sort(function(a,b){ return n[b]-n[a]||a.localeCompare(b); }).map(function(z){
    var h=window.CASE.filter(function(x){ return x.zona===z; })[0];
    return {zona:z, nome: z===h.comune? z : z+' ('+h.comune+')', n:n[z]};
  });
};
