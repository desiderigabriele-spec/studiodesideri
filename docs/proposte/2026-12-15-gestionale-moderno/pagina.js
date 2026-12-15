(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var ic = function (n, c) { return '<svg class="ic ' + (c || '') + '" aria-hidden="true"><use href="#i-' + n + '"/></svg>'; };
  var eur = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); };

  /* ---------- dati di esempio ---------- */
  var VOCI = [['oggi', 'Oggi'], ['agenda', 'Agenda'], ['pratiche', 'Pratiche'], ['persone', 'Persone'], ['immobili', 'Immobili e incarichi'], ['soldi', 'Ore e soldi'], ['zone', 'Zone e mercato'], ['report', 'Report']];
  var MESI = [['Lug', 'luglio', 3200], ['Ago', 'agosto', 4100], ['Set', 'settembre', 2900], ['Ott', 'ottobre', 5200], ['Nov', 'novembre', 3800], ['Dic', 'dicembre', 4700]];
  var TIPI = [['Sanatorie', 12, '#C4705E'], ['Successioni', 8, '#5F88BD'], ['Catasto', 9, '#AC8820'], ['Progetti', 5, '#5A9E78']];
  var AGENDA = [
    ['09:30', 'Sopralluogo per il bagno', 'Via di esempio 12, Lamporecchio', 'Sopralluogo', 'b', '#1E4E8C'],
    ['11:30', 'In Comune per le integrazioni', 'Ufficio tecnico, Comune di esempio', 'Ufficio', 'g', '#C99A1B'],
    ['15:00', 'Visita in Viale di esempio', 'Viale di esempio 27, Larciano', 'Visita', 'r', '#B8432F'],
    ['16:30', 'Telefonata con l’impresa', 'Al telefono', 'Telefonata', 'v', '#2E7D4F']
  ];
  var DAFARE = [
    ['Rispondere alla richiesta del Comune', 'Pratica sanatoria · Via di esempio 12', 'Scaduta da 2 giorni', 'r'],
    ['Consegnare le integrazioni', 'Pratica 3 · 18 dicembre', 'Tra 3 giorni', 'g'],
    ['Fine istruttoria del Comune', 'Pratica 5 · 20 dicembre', 'Tra 5 giorni', 'g'],
    ['Segnalazione di agibilità', 'Pratica 6 · 25 dicembre', 'Tra 10 giorni', 'n']
  ];
  // id, contratto, tipo, disegno, via, zona, prezzo, camere, bagni, mq, chi, preferito
  var CASE = [
    ['villetta', 'vendita', 'Villetta', 'villetta', 'Via di esempio 12', 'Lamporecchio', 248000, 3, 2, 140, 'G', 1],
    ['app2', 'affitto', 'Appartamento', 'condominio', 'Piazza di esempio 3', 'Lamporecchio', 750, 2, 1, 85, 'A', 0],
    ['app3', 'affitto', 'Appartamento', 'condominio', 'Viale di esempio 27', 'Larciano', 650, 2, 1, 70, 'A', 1],
    ['terreno', 'vendita', 'Terreno', 'terreno', 'Via di esempio snc', 'Lamporecchio', 38000, 0, 0, 4200, 'G', 0],
    ['app5', 'vendita', 'Appartamento', 'condominio', 'Via di esempio 48', 'Vinci', 185000, 2, 1, 95, 'A', 0],
    ['capannone', 'vendita', 'Capannone', 'capannone', 'Via di esempio 5', 'Larciano', 290000, 0, 1, 600, 'T', 0],
    ['casale', 'vendita', 'Casale', 'casale', 'Vicolo di esempio 2', 'Cerreto Guidi', 265000, 4, 2, 120, 'T', 0],
    ['rustico', 'vendita', 'Rustico', 'rustico', 'Strada di esempio 15', 'Lamporecchio', 210000, 4, 2, 180, 'G', 1],
    ['bilo', 'affitto', 'Appartamento', 'condominio', 'Piazzetta di esempio 8', 'Vinci', 580, 1, 1, 55, 'A', 0],
    ['palazzina', 'vendita', 'Palazzina', 'palazzina', 'Via di esempio 21', 'Lamporecchio', 395000, 8, 4, 310, 'T', 0],
    ['app8', 'venduto', 'Appartamento', 'condominio', 'Via di esempio 90', 'Monsummano Terme', 120000, 2, 1, 60, 'A', 0],
    ['villa2', 'venduto', 'Villetta', 'villetta', 'Via di esempio 33', 'Vinci', 232000, 3, 2, 130, 'G', 0]
  ];
  var CHI = { T: 'Titolare di esempio', G: 'Geometra di esempio', A: 'Agente di esempio' };
  var INIZ = { T: 'TE', G: 'GE', A: 'AE' };

  /* ---------- disegni ---------- */
  var COL = { wall: '#F1E6D4', wall2: '#E4DCCB', roof: '#C7694F', roof2: '#A9533C', win: '#6B7C99', door: '#7A4B36', hill: '#CBDDC0', gr: '#B7D0AE', leaf: '#86B492', leaf2: '#6FA07E', trunk: '#7A5C45', cyp: '#5E8C6E', cond: '#E3E6EE', stone: '#E2D5BE' };
  function albero(x, y, s) { s = s || 1; return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><rect x="-2" y="-8" width="4" height="12" rx="1.5" fill="' + COL.trunk + '"/><circle cx="0" cy="-17" r="11" fill="' + COL.leaf + '"/><circle cx="-5" cy="-13" r="7" fill="' + COL.leaf2 + '" opacity=".55"/></g>'; }
  function cipresso(x, y, s) { s = s || 1; return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><rect x="-1.5" y="-6" width="3" height="10" rx="1" fill="' + COL.trunk + '"/><ellipse cx="0" cy="-24" rx="6.5" ry="21" fill="' + COL.cyp + '"/></g>'; }
  function finestra(x, y, w, h) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" rx="2" fill="' + COL.win + '"/>'; }
  function coppi(x1, x2, y1, y2, n) { var s = ''; for (var i = 1; i <= n; i++) { var y = y1 + (y2 - y1) * i / (n + 1); s += '<path d="M' + x1 + ' ' + y + 'H' + x2 + '" stroke="' + COL.roof2 + '" stroke-width="1.5" opacity=".55"/>'; } return s; }
  function terra() { return '<ellipse cx="120" cy="146" rx="170" ry="40" fill="' + COL.hill + '"/><rect x="0" y="122" width="240" height="28" fill="' + COL.gr + '"/>'; }
  var DIS = {
    villetta: function () { return albero(32, 128) + albero(208, 130, .85) +
      '<rect x="80" y="76" width="80" height="48" rx="3" fill="' + COL.wall + '"/><polygon points="70,80 120,44 170,80" fill="' + COL.roof + '"/>' + coppi(86, 154, 56, 80, 3) +
      '<rect x="140" y="46" width="9" height="18" fill="' + COL.roof2 + '"/><rect x="109" y="96" width="16" height="28" rx="2" fill="' + COL.door + '"/>' + finestra(88, 88, 14, 16) + finestra(138, 88, 14, 16); },
    casale: function () { return cipresso(30, 128) + cipresso(212, 128, .9) +
      '<rect x="56" y="76" width="124" height="48" rx="3" fill="' + COL.wall + '"/><rect x="146" y="46" width="34" height="34" fill="' + COL.wall2 + '"/><polygon points="142,48 163,32 184,48" fill="' + COL.roof + '"/><polygon points="48,80 66,62 160,62 172,80" fill="' + COL.roof + '"/>' + coppi(60, 166, 62, 80, 2) +
      '<path d="M104 124V106a9 9 0 0 1 18 0v18z" fill="' + COL.door + '"/>' + finestra(72, 92, 12, 16) + finestra(138, 92, 12, 16) + finestra(157, 56, 9, 14); },
    palazzina: function () { return albero(34, 128, .9) + albero(210, 130, .8) +
      '<rect x="74" y="44" width="92" height="80" rx="3" fill="' + COL.wall + '"/><rect x="68" y="38" width="104" height="9" rx="3" fill="' + COL.roof + '"/>' +
      [0, 1, 2].map(function (r) { return [0, 1, 2].map(function (c) { return finestra(86 + c * 26, 54 + r * 20, 14, 12); }).join(''); }).join('') + '<rect x="108" y="108" width="24" height="16" rx="2" fill="' + COL.door + '"/><rect x="166" y="82" width="34" height="42" rx="3" fill="' + COL.wall2 + '"/><polygon points="162,84 183,70 204,84" fill="' + COL.roof + '"/>'; },
    rustico: function () { return cipresso(38, 128) + albero(206, 130, .85) +
      '<rect x="68" y="78" width="104" height="46" rx="3" fill="' + COL.stone + '"/><polygon points="58,82 80,56 160,56 182,82" fill="' + COL.roof + '"/>' + coppi(66, 174, 56, 82, 3) +
      '<path d="M100 124V104a10 10 0 0 1 20 0v20z" fill="' + COL.door + '"/><rect x="132" y="92" width="14" height="12" rx="2" fill="' + COL.win + '"/><rect x="78" y="92" width="14" height="12" rx="2" fill="' + COL.win + '"/><rect x="68" y="86" width="104" height="3" fill="' + COL.door + '" opacity=".5"/>'; },
    condominio: function () { return albero(30, 128, .9) + albero(214, 130, .8) +
      '<rect x="84" y="34" width="72" height="90" rx="3" fill="' + COL.cond + '"/><rect x="80" y="30" width="80" height="7" rx="3" fill="' + COL.win + '"/>' +
      [0, 1, 2, 3].map(function (r) { return [0, 1, 2].map(function (c) { return finestra(93 + c * 20, 46 + r * 18, 11, 11); }).join(''); }).join('') +
      '<rect x="112" y="108" width="16" height="16" rx="2" fill="' + COL.door + '"/><rect x="156" y="68" width="40" height="56" rx="3" fill="' + COL.wall + '"/><polygon points="152,70 176,54 200,70" fill="' + COL.roof + '"/>' + finestra(164, 80, 10, 12) + finestra(180, 80, 10, 12) + finestra(164, 100, 10, 12) + finestra(180, 100, 10, 12); },
    capannone: function () { return albero(28, 130, .85) + albero(214, 130, .8) +
      '<rect x="50" y="78" width="140" height="46" rx="3" fill="' + COL.cond + '"/><polygon points="44,82 62,58 178,58 196,82" fill="' + COL.roof + '"/>' + coppi(52, 188, 58, 82, 2) +
      '<rect x="96" y="92" width="48" height="32" rx="2" fill="' + COL.win + '"/><path d="M96 100h48M96 108h48M96 116h48" stroke="#fff" opacity=".35"/>' + finestra(60, 90, 22, 8) + finestra(158, 90, 22, 8); },
    terreno: function () {
      var o = function (x, y, s) { return '<g transform="translate(' + x + ' ' + y + ') scale(' + s + ')"><path d="M-1.5 4C-1 -2 -3 -6 -4 -9M1.5 4C1 -2 3 -6 4 -9" stroke="' + COL.trunk + '" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="0" cy="-14" rx="12" ry="9" fill="#9DB596"/><ellipse cx="-3" cy="-12" rx="7" ry="5" fill="#7F9E7C" opacity=".6"/></g>'; };
      return '<path d="M-10 124Q60 96 130 110T250 100V150H-10z" fill="#CFDDC0"/><path d="M-10 138Q70 112 140 126T250 118V150H-10z" fill="#BCD1AE"/><path d="M20 136L96 118M44 142L126 122M78 146L160 126" stroke="#A9C29B" stroke-width="3" stroke-linecap="round"/>' +
        o(52, 112, .9) + o(96, 106, .85) + o(140, 112, .9) + o(184, 106, .85) + o(118, 130, 1.1) + o(172, 134, 1.1);
    }
  };
  function disegno(t) { return '<svg class="dis" viewBox="0 0 240 150" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">' + (t === 'terreno' ? '' : terra()) + DIS[t]() + '</svg>'; }

  /* ---------- pezzi comuni ---------- */
  function navVoci(tel, attiva) {
    var lista = tel ? [['oggi', 'Oggi'], ['agenda', 'Agenda'], ['pratiche', 'Pratiche'], ['immobili', 'Immobili e incarichi'], ['altro', 'Altre voci']] : VOCI;
    return lista.map(function (v) {
      var cur = v[0] === attiva ? ' aria-current="page"' : '';
      var go = (v[0] === 'oggi' || v[0] === 'immobili') ? ' data-vai="' + v[0] + '"' : '';
      return '<button type="button" class="nv"' + cur + go + (tel ? '' : ' data-tip="' + v[1] + '"') + ' aria-label="' + v[1] + '">' + ic(v[0] === 'altro' ? 'altro' : v[0] === 'soldi' ? 'soldi' : v[0]) + '</button>';
    }).join('');
  }
  function testa(titolo, sub, tel) {
    var cerca = tel ? '<button type="button" class="tondo" aria-label="Cerca">' + ic('cerca') + '</button>' :
      '<form class="cerca" role="search" onsubmit="return false"><input type="search" placeholder="Cerca pratiche, persone, immobili…" aria-label="Cerca pratiche, persone, immobili"><button type="submit" aria-label="Cerca">' + ic('cerca') + '</button></form><button type="button" class="tondo" aria-label="Messaggi">' + ic('msg') + '</button>';
    return '<header class="top"><div><h1>' + titolo + '</h1><p class="sub">' + sub + '</p></div><div class="azioni">' + cerca +
      '<button type="button" class="tondo" aria-label="Avvisi, 3 nuovi">' + ic('avvisi') + '<span class="num" aria-hidden="true">3</span></button></div></header>';
  }
  function cornice(tel, attiva, corpo) {
    if (tel) return '<div class="app tel"><div class="scorri">' + corpo + '</div><nav class="barra" aria-label="Voci del programma">' + navVoci(true, attiva) + '</nav></div>';
    return '<div class="app pc"><aside class="nav"><nav class="pillola" aria-label="Voci del programma">' + navVoci(false, attiva) + '<span class="spazio"></span>' +
      '<button type="button" class="nv" data-tip="Impostazioni" aria-label="Impostazioni">' + ic('imp') + '</button><button type="button" class="nv" data-tip="Aiuto" aria-label="Aiuto">' + ic('aiuto') + '</button></nav>' +
      '<div class="fuori"><button type="button" class="nv" data-tip="Esci" aria-label="Esci">' + ic('esci') + '</button><span class="io" role="img" aria-label="Martina di esempio, entrata">ME</span></div></aside><main class="main">' + corpo + '</main></div>';
  }

  /* ---------- Oggi ---------- */
  function numeri() {
    var d = [
      ['Immobili in carico', 'casa', '10', 'su', '+11,1%', 'v', 'il mese scorso 9', 't1'],
      ['Pratiche aperte', 'pratiche', '34', 'su', '+6,3%', 'v', 'il mese scorso 32', 't2'],
      ['Incarichi in scadenza', 'orologio', '2', 'su', '+1', 'g', 'nei prossimi 30 giorni · il mese scorso 1', 't3'],
      ['Da riscuotere', 'soldi', '€ 2.370', 'sotto', '−10,2%', 'v', 'il mese scorso € 2.640', 't4']
    ];
    return '<div class="numeri">' + d.map(function (x) {
      return '<section class="cd num-c" aria-label="' + x[0] + ': ' + x[2] + ', ' + x[6] + '"><div class="num-t"><span class="cerchio" style="background:var(--' + x[7] + ')">' + ic(x[1]) + '</span><h2>' + x[0] + '</h2><button type="button" class="pm" aria-label="Altre azioni: ' + x[0] + '">' + ic('altro') + '</button></div>' +
        '<div class="num-b"><span class="valore">' + x[2] + '</span><span class="bollino st-' + x[5] + '">' + ic(x[3]) + x[4] + '</span></div><div class="prima">' + x[6] + '</div></section>';
    }).join('') + '</div>';
  }
  function grafico(n) {
    var dati = MESI.slice(6 - n), max = 6000, righe = [0, 1500, 3000, 4500, 6000];
    var testo = dati.map(function (m) { return m[1] + ' ' + eur(m[2]) + ' euro'; }).join(', ');
    return '<div class="gr" role="img" aria-label="Incassi per mese, in euro: ' + testo + '. Il mese corrente è dicembre.">' +
      '<div class="gr-y" aria-hidden="true" style="margin-top:40px;margin-bottom:30px">' + righe.map(function (v) { return '<span style="top:' + (100 - v / max * 100) + '%">' + eur(v) + '</span>'; }).join('') + '</div>' +
      '<div class="gr-a" aria-hidden="true"><div class="linee">' + righe.map(function (v) { return '<i style="top:' + (100 - v / max * 100) + '%"></i>'; }).join('') + '</div>' +
      '<div class="barre" style="grid-template-columns:repeat(' + n + ',minmax(0,1fr))">' + dati.map(function (m, i) {
        return '<div class="bc"><div class="bar' + (i === n - 1 ? ' on' : '') + '" style="height:' + (m[2] / max * 100) + '%"><span class="tip">€ ' + eur(m[2]) + '</span></div><span class="mese">' + m[0] + '</span></div>';
      }).join('') + '</div></div></div>';
  }
  function ciambella() {
    var r = 85, C = 2 * Math.PI * r, tot = TIPI.reduce(function (s, t) { return s + t[1]; }, 0), off = 0, gap = 3;
    var segs = TIPI.map(function (t) { var l = t[1] / tot * C; var s = '<circle cx="100" cy="100" r="' + r + '" fill="none" stroke="' + t[2] + '" stroke-width="30" stroke-dasharray="' + (l - gap) + ' ' + (C - l + gap) + '" stroke-dashoffset="' + (-off) + '"/>'; off += l; return s; }).join('');
    var lab = TIPI.map(function (t) { return t[0] + ' ' + t[1]; }).join(', ');
    return '<div class="cia"><div style="position:relative;width:200px;height:200px;flex:none" role="img" aria-label="Pratiche aperte per tipo, totale ' + tot + ': ' + lab + '"><svg width="200" height="200" viewBox="0 0 200 200" aria-hidden="true" style="transform:rotate(-90deg)">' + segs + '</svg>' +
      '<div aria-hidden="true" style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center"><span class="cia-n">' + tot + '</span><span class="cia-s">pratiche aperte</span></div></div>' +
      '<ul class="leg">' + TIPI.map(function (t) { return '<li><i style="background:' + t[2] + '"></i>' + t[0] + '<b>' + t[1] + '</b></li>'; }).join('') + '</ul></div>';
  }
  function oggi(tel) {
    var ag = '<ul class="el">' + AGENDA.map(function (a) { return '<li><button type="button" class="riga"><span class="ora">' + a[0] + '</span><span><span class="tt">' + a[1] + '</span><span class="ll">' + a[2] + '</span></span><span class="tp st-' + a[4] + '"><i style="background:' + a[5] + '"></i>' + a[3] + '</span></button></li>'; }).join('') + '</ul>';
    var df = '<ul class="el">' + DAFARE.map(function (a) { return '<li><button type="button" class="riga df"><span><span class="tt">' + a[0] + '</span><span class="ll">' + a[1] + '</span></span><span class="tp st-' + a[3] + '">' + a[2] + '</span></button></li>'; }).join('') + '</ul>';
    var menu = '<label class="menu"><span class="sr" style="position:absolute;left:-9999px">Periodo</span>' + ic('agenda', 'p') + '<select data-per aria-label="Periodo"><option value="6">Ultimi 6 mesi</option><option value="3">Ultimi 3 mesi</option></select>' + ic('giu', 'p ch') + '</label>';
    var corpo = testa('Buongiorno, Martina', 'Ecco cosa c’è oggi in studio e in agenzia', tel) + numeri() +
      '<div class="righe2"><section class="cd"><div class="cd-t"><div><h2>Incassi</h2><small>Mese corrente: dicembre</small></div>' + menu + '</div><div data-gr>' + grafico(6) + '</div></section>' +
      '<section class="cd"><div class="cd-t"><div><h2>Pratiche per tipo</h2><small>Aperte oggi</small></div></div>' + ciambella() + '</section></div>' +
      '<div class="righe3"><section class="cd"><div class="cd-t"><h2>Agenda di oggi</h2></div>' + ag + '</section><section class="cd"><div class="cd-t"><h2>Da fare</h2></div>' + df + '</section></div>';
    return cornice(tel, 'oggi', corpo);
  }

  /* ---------- Immobili ---------- */
  function prezzoTxt(c) { return c[1] === 'affitto' ? '€ ' + eur(c[6]) + '<small>/mese</small>' : '€ ' + eur(c[6]); }
  function cartellino(c, i, pref) {
    var et = c[1] === 'vendita' ? 'In vendita' : c[1] === 'affitto' ? 'In affitto' : 'Venduto';
    var tr = c[7] ? '<span>' + ic('letto', 'p') + c[7] + '</span>' : '';
    var bg = c[8] ? '<span>' + ic('bagno', 'p') + c[8] + '</span>' : '';
    return '<article class="cart" data-id="' + c[0] + '"><div class="arte s' + (i % 4 + 1) + '">' + disegno(c[3]) + '<span class="et' + (c[1] === 'venduto' ? ' v' : '') + '">' + et + '</span>' +
      '<button type="button" class="stella" data-st="' + c[0] + '" aria-pressed="' + (pref ? 'true' : 'false') + '" aria-label="Preferito: ' + c[4] + ', ' + c[5] + '">' + ic('stella') + '</button></div>' +
      '<div class="cb"><div class="prezzo">' + prezzoTxt(c) + '</div><div class="ind" title="' + c[4] + '">' + c[4] + '</div><div class="zn">' + ic('zone', 'p') + '<span>' + c[5] + ' · ' + c[2] + '</span></div>' +
      '<div class="car">' + tr + bg + '<span>' + ic('mq', 'p') + eur(c[9]) + ' m²</span><span class="seg ' + c[10] + '" role="img" aria-label="Lo segue: ' + CHI[c[10]] + '">' + INIZ[c[10]] + '</span></div></div></article>';
  }
  function immobili(tel) {
    var inCarico = CASE.filter(function (c) { return c[1] !== 'venduto'; }).length;
    var tipi = [], zone = [];
    CASE.forEach(function (c) { if (tipi.indexOf(c[2]) < 0) tipi.push(c[2]); if (zone.indexOf(c[5]) < 0) zone.push(c[5]); });
    var sel = function (ico, nome, tutti, opz, k) { return '<label class="menu">' + ic(ico, 'p') + '<select data-f="' + k + '" aria-label="' + nome + '"><option value="">' + tutti + '</option>' + opz.map(function (o) { return '<option>' + o + '</option>'; }).join('') + '</select>' + ic('giu', 'p ch') + '</label>'; };
    var schede = '<div class="schede" role="group" aria-label="Quali immobili">' + [['tutti', 'Tutti'], ['vendita', 'In vendita'], ['affitto', 'In affitto'], ['pref', 'Preferiti'], ['venduto', 'Venduti']].map(function (s, i) { return '<button type="button" data-sc="' + s[0] + '" aria-pressed="' + (i === 0) + '">' + s[1] + '</button>'; }).join('') + '</div>';
    var campo = '<label class="campo">' + ic('cerca', 'p') + '<input type="search" data-q placeholder="Indirizzo, zona o codice" aria-label="Indirizzo, zona o codice"></label>';
    var nuovo = '<button type="button" class="primario">' + ic('piu') + 'Nuovo immobile</button>';
    var menu = sel('casa', 'Tipo', 'Ogni tipo', tipi, 'tipo') + sel('zone', 'Zona', 'Tutte le zone', zone, 'zona') +
      '<label class="menu">' + ic('ordina', 'p') + '<select data-f="ord" aria-label="Ordina"><option value="">Più recenti</option><option value="basso">Prezzo più basso</option><option value="alto">Prezzo più alto</option><option value="mq">Superficie</option></select>' + ic('giu', 'p ch') + '</label>';
    var filtri = tel ? '<section class="cd filtri" aria-label="Filtri"><div class="scorr">' + schede + '</div>' + campo + nuovo + '<div class="f2"><div class="righe-menu">' + menu + '</div><p class="conta" data-conta aria-live="polite"></p></div></section>'
      : '<section class="cd filtri" aria-label="Filtri"><div class="f1">' + schede + campo + nuovo + '</div><div class="f2"><div class="righe-menu">' + menu + '</div><p class="conta" data-conta aria-live="polite"></p></div></section>';
    return cornice(tel, 'immobili', testa('Immobili', inCarico + ' immobili in carico in questo momento', tel) + filtri + '<div class="griglia" data-gri></div>');
  }
  function attivaImmobili(app) {
    var st = { sc: 'tutti', q: '', tipo: '', zona: '', ord: '' }, pref = {};
    CASE.forEach(function (c) { pref[c[0]] = !!c[11]; });
    var gri = $('[data-gri]', app), conta = $('[data-conta]', app);
    function disegna() {
      var q = st.q.trim().toLowerCase();
      var l = CASE.map(function (c, i) { return [c, i]; }).filter(function (p) {
        var c = p[0];
        if (st.sc === 'tutti' && c[1] === 'venduto') return false;
        if (st.sc === 'vendita' && c[1] !== 'vendita') return false;
        if (st.sc === 'affitto' && c[1] !== 'affitto') return false;
        if (st.sc === 'venduto' && c[1] !== 'venduto') return false;
        if (st.sc === 'pref' && !pref[c[0]]) return false;
        if (st.tipo && c[2] !== st.tipo) return false;
        if (st.zona && c[5] !== st.zona) return false;
        if (q && (c[4] + ' ' + c[5] + ' ' + c[0]).toLowerCase().indexOf(q) < 0) return false;
        return true;
      });
      if (st.ord === 'basso' || st.ord === 'alto') l.sort(function (a, b) { return (a[0][6] - b[0][6]) * (st.ord === 'alto' ? -1 : 1); });
      if (st.ord === 'mq') l.sort(function (a, b) { return b[0][9] - a[0][9]; });
      gri.innerHTML = l.length ? l.map(function (p) { return cartellino(p[0], p[1], pref[p[0][0]]); }).join('') : '<p class="vuoto">Nessun immobile con questi filtri.</p>';
      var v = l.filter(function (p) { return p[0][1] !== 'affitto'; }).map(function (p) { return p[0][6]; });
      var a = l.filter(function (p) { return p[0][1] === 'affitto'; }).map(function (p) { return p[0][6]; });
      var med = function (x) { return Math.round(x.reduce(function (s, n) { return s + n; }, 0) / x.length); };
      var t = '<b>' + l.length + '</b> ' + (l.length === 1 ? 'immobile' : 'immobili');
      if (v.length) t += ' · prezzo medio € ' + eur(med(v));
      if (a.length) t += ' · affitto medio € ' + eur(med(a)) + '/mese';
      conta.innerHTML = t;
    }
    app.addEventListener('click', function (e) {
      var b = e.target.closest('[data-sc]');
      if (b) { st.sc = b.getAttribute('data-sc'); app.querySelectorAll('[data-sc]').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); }); disegna(); return; }
      var s = e.target.closest('[data-st]');
      if (s) { var id = s.getAttribute('data-st'); pref[id] = !pref[id]; if (st.sc === 'pref') disegna(); else s.setAttribute('aria-pressed', pref[id] ? 'true' : 'false'); }
    });
    app.addEventListener('input', function (e) { if (e.target.matches('[data-q]')) { st.q = e.target.value; disegna(); } });
    app.addEventListener('change', function (e) { var k = e.target.getAttribute('data-f'); if (k) { st[k] = e.target.value; disegna(); } });
    disegna();
  }

  /* ---------- pagina ---------- */
  var schermata = 'oggi';
  var pcBox = $('#pc'), telBox = $('#tel'), vetr = $('#vetrina-pc');
  function scala() {
    var app = $('.app', pcBox); if (!app) return;
    var k = Math.min(1, vetr.clientWidth / 1440);
    app.style.transform = 'scale(' + k + ')';
    pcBox.style.width = (1440 * k) + 'px';
    pcBox.style.height = (app.offsetHeight * k) + 'px';
    vetr.style.setProperty('--k', k);
  }
  function monta() {
    var f = schermata === 'oggi' ? oggi : immobili;
    pcBox.innerHTML = f(false); telBox.innerHTML = f(true);
    document.querySelectorAll('.comandi [data-s]').forEach(function (b) { b.setAttribute('aria-pressed', b.getAttribute('data-s') === schermata ? 'true' : 'false'); });
    [pcBox, telBox].forEach(function (box) {
      var app = $('.app', box);
      if (schermata === 'immobili') attivaImmobili(app);
    });
    scala();
    var a = $('.app', pcBox);
    if (a && window.ResizeObserver) { if (monta.ro) monta.ro.disconnect(); monta.ro = new ResizeObserver(scala); monta.ro.observe(a); }
  }
  document.addEventListener('click', function (e) {
    var b = e.target.closest('[data-s],[data-vai]');
    if (b) { var s = b.getAttribute('data-s') || b.getAttribute('data-vai'); if (s !== schermata) { schermata = s; monta(); } return; }
    var bar = e.target.closest('.bar');
    document.querySelectorAll('.bar.sel').forEach(function (x) { if (x !== bar) x.classList.remove('sel'); });
    if (bar) bar.classList.toggle('sel');
  });
  document.addEventListener('change', function (e) {
    if (e.target.matches('[data-per]')) { var box = e.target.closest('.cd'); $('[data-gr]', box).innerHTML = grafico(+e.target.value); }
  });
  window.addEventListener('resize', scala);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(scala);
  monta();
})();
