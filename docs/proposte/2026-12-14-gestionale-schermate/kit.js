(function(){
const P={oggi:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/>',cal:'<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',lista:'<path d="M9 6h11M9 12h11M9 18h11M4 6h.01M4 12h.01M4 18h.01"/>',sveglia:'<circle cx="12" cy="13" r="7"/><path d="M12 10v3l2 2M5 4 3 6M19 4l2 2"/>',cart:'<path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>',timbro:'<path d="M5 21h14M7 17h10v-3H7zM10 14V8a2 2 0 1 1 4 0v6"/>',euro:'<path d="M17 6a7 7 0 1 0 0 12M4 10h9M4 14h9"/>',pers:'<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',casa:'<path d="M3 11 12 4l9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',chiave:'<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M16 7l3 3"/>',mappa:'<path d="m3 6 6-2 6 2 6-2v14l-6 2-6-2-6 2zM9 4v14M15 6v14"/>',graf:'<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',tel:'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',msg:'<path d="M4 5h16v11H9l-5 4z"/>',doc:'<path d="M6 3h8l4 4v14H6zM14 3v4h4M9 13h6M9 17h6"/>',piu:'<path d="M12 5v14M5 12h14"/>',filtro:'<path d="M3 5h18l-7 8v6l-4-2v-4z"/>',freccia:'<path d="m9 6 6 6-6 6"/>'};
const i=n=>`<svg class="i" viewBox="0 0 24 24">${P[n]||''}</svg>`;
const voci=[['g','Ogni giorno'],['oggi','Oggi'],['cal','Agenda'],['lista','Cose da fare','5'],['sveglia','Scadenze','3'],['g','Studio tecnico'],['cart','Pratiche'],['timbro','Protocollo'],['euro','Ore e soldi'],['g','Agenzia'],['chiave','Incarichi'],['mappa','Zone e mercato'],['g','Archivio'],['pers','Persone'],['casa','Immobili'],['graf','Report']];
const lat=att=>'<aside class="lat"><div class="marchio"><i></i>Gestionale</div><div class="nuovo">+ Nuovo</div>'+voci.map(v=>v[0]==='g'?`<div class="gr">${v[1]}</div>`:`<div class="v${v[1]===att?' att':''}">${i(v[0])}${v[1]}${v[2]&&v[1]!==att?`<em>${v[2]}</em>`:''}</div>`).join('')+'</aside>';
const G=window.G={i,
 bollo:(t,c)=>`<span class="bollo ${c||'gri'}">${t}</span>`,
 numeri:(l,cls)=>`<div class="numeri ${cls||''}">`+l.map(n=>`<div class="n ${n[4]||''}" style="--tinta:${n[3]}"><i class="pall"></i><div class="et">${n[0]}</div><div class="val">${n[1]}</div><div class="sotto">${n[2]}</div></div>`).join('')+'</div>',
 scheda:(t,h,link,st)=>`<div class="scheda" ${st?`style="${st}"`:''}>${t?`<h4>${t}${link?` <a>${link}</a>`:''}</h4>`:''}${h}</div>`,
 ev:l=>l.map(e=>`<div class="ev" style="--tinta:${e[4]}"><span class="ora">${e[0]}</span><span><b>${e[1]}</b><small>${e[2]}</small></span><span class="tipo">${e[3]}</span></div>`).join(''),
 righe:l=>l.map(s=>`<div class="rg"><span><b>${s[0]}</b><br><small>${s[1]}</small></span><span>${s[2]||''}</span></div>`).join(''),
 filtri:l=>'<div class="filtri">'+l.map(c=>`<span class="chip${c[1]===1?' att':''}">${c[0]}${c[2]?`<em>${c[2]}</em>`:''}</span>`).join('')+'</div>',
 tab:(th,rows)=>'<table><thead><tr>'+th.map(h=>`<th${h.startsWith('#')?' class="num"':''}>${h.replace('#','')}</th>`).join('')+'</tr></thead><tbody>'+rows.map(r=>`<tr${r.sel?' class="sel"':''}>`+(r.c||r).map((c,k)=>`<td${th[k].startsWith('#')?' class="num"':''}>${c}</td>`).join('')+'</tr>').join('')+'</tbody></table>',
 casa:c=>`<div class="casa"><div class="foto">foto dell'immobile<span class="bollo st ${c[4]}">${c[3]}</span><span class="pr">${c[2]}</span></div><div class="tx"><b>${c[0]}</b><small>${c[1]}</small><div class="dati">${(c[5]||[]).map(d=>`<span>${d}</span>`).join('')}</div></div></div>`,
 testa:(t,s,az)=>`<div class="testa"><div><h3>${t}</h3>${s?`<p>${s}</p>`:''}</div>${az?`<div class="azioni">${az}</div>`:''}</div>`,
 bt:(t,c,ic)=>`<span class="bt ${c||''}">${ic?i(ic):''}${t}</span>`,
 kv:l=>'<dl class="kv">'+l.map(x=>`<dt>${x[0]}</dt><dd>${x[1]}</dd>`).join('')+'</dl>',
 pc:(att,h)=>`<p class="scorri">Sul telefono: scorri di lato dentro il riquadro per vedere tutta la schermata →</p><div class="cornice"><div class="pc-esterno"><div class="pc">${lat(att)}<div class="lav"><div class="alto"><div class="cerca">Cerca una persona, una pratica, un immobile…</div><div class="av">TE</div></div>${h}</div></div></div></div>`,
 tel:(tit,att,h)=>`<div class="cornice" style="width:min(390px,100%)"><div class="tel"><div class="alto"><h3>${tit}</h3><div class="av">TE</div></div><div class="corpo">${h}</div><div class="barra">${['Oggi','Pratiche','+','Incarichi','Altro'].map(b=>b==='+'?'<span><div class="piu">+</div></span>':`<span${b===att?' class="att"':''}>${b}</span>`).join('')}</div></div></div>`,
 pagina(c){
  const b=c.blocchi.map(x=>`<h2>${x.t}</h2>${x.sotto?`<p class="sotto-h2">${x.sotto}</p>`:''}`+(x.pc?G.pc(x.pc.att,x.pc.html):`<div class="tel-riga">${G.tel(x.tel.titolo,x.tel.att,x.tel.html)}<div class="tel-testo">${x.lato||''}</div></div>`)).join('');
  document.body.innerHTML=`<div class="pagina"><div class="occhiello">${c.occhiello}</div><h1>${c.titolo}</h1><p class="intro">${c.intro}</p><span class="dc">Dati di esempio: nomi, numeri e importi sono inventati</span>
  <div class="scelta" role="group" aria-label="Scegli la veste"><span>Veste:</span><button type="button" data-v="c">C · Colore pieno</button><button type="button" data-v="a">A · Blu di studio</button><button type="button" data-v="b">B · Carta calda</button></div>
  <div class="nota">${c.note.map(n=>`<div><h3>${n[0]}</h3><p>${n[1]}</p></div>`).join('')}</div>
  <div id="palco" data-veste="c">${b}</div>
  <div class="dom"><h2 style="margin-top:0">Cosa mi serve da te</h2><ol>${c.domande.map(d=>`<li>${d}</li>`).join('')}</ol></div></div>`;
  const palco=document.getElementById('palco'),bb=[...document.querySelectorAll('.scelta button')];
  const scegli=v=>{palco.dataset.veste=v;bb.forEach(x=>x.setAttribute('aria-pressed',x.dataset.v===v));try{localStorage.setItem('veste',v)}catch(e){}};
  bb.forEach(x=>x.addEventListener('click',()=>scegli(x.dataset.v)));
  let v='c';try{v=localStorage.getItem('veste')||'c'}catch(e){}
  scegli(['a','b','c'].includes(v)?v:'c');
  const misura=()=>document.querySelectorAll('.pc-esterno').forEach(e=>{const p=e.firstElementChild,s=Math.min(1,Math.max(.62,e.clientWidth/1180));p.style.transform=`scale(${s})`;p.style.marginRight=-(1180*(1-s))+'px';p.style.marginBottom=-(p.offsetHeight*(1-s))+'px'});
  misura();addEventListener('resize',misura);if(document.fonts)document.fonts.ready.then(misura);
 }};
})();
