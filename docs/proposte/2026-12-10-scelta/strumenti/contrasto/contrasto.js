// contrasto vero: tolgo il testo, fotografo lo sfondo, per ogni riga di testo prendo il pixel di sfondo che dà il contrasto peggiore
const { chromium } = require('playwright'); const fs=require('fs');
const lum=(r,g,b)=>{const f=c=>{c/=255;return c<=.03928?c/12.92:((c+.055)/1.055)**2.4};return .2126*f(r)+.7152*f(g)+.0722*f(b)};
const cr=(a,b)=>(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
(async()=>{ const br=await chromium.launch(); const [url,sel,vw,vh,wait]=process.argv.slice(2);
  const p=await (await br.newContext({viewport:{width:+vw,height:+vh}})).newPage(); await p.goto(url); await p.waitForTimeout(+(wait||800));
  const items=await p.evaluate((sel)=>{ const out=[]; document.querySelectorAll(sel).forEach(root=>{ root.querySelectorAll('*').forEach(el=>{
      const t=[...el.childNodes].filter(n=>n.nodeType===3&&n.textContent.trim()).map(n=>n.textContent.trim()).join(' '); if(!t) return;
      const rg=document.createRange(); rg.selectNodeContents(el); const r=rg.getBoundingClientRect(); if(r.width<2||r.bottom<0||r.top>innerHeight) return; const cs=getComputedStyle(el);
      if(cs.visibility==='hidden'||cs.display==='none'||el.closest('.dc')) return;
      out.push({t:t.slice(0,30),x:r.x,y:r.y,w:r.width,h:r.height,c:cs.color,fs:parseFloat(cs.fontSize),fw:+cs.fontWeight}); }); }); return out; },sel);
  await p.addStyleTag({content:sel.split(',').map(s=>s+' *').join(',')+'{color:transparent!important;text-shadow:none!important}'+sel.split(',').map(s=>s+' svg').join(',')+'{visibility:hidden} .dc{visibility:hidden!important}'});
  const tempi=(process.argv[7]||'').split(',').filter(Boolean).map(Number); fs.writeFileSync('citems.json',JSON.stringify(items));
  if(!tempi.length){ await p.waitForTimeout(200); await p.screenshot({path:'cfondo.png'}); }
  else for(const t of tempi){ await p.evaluate(t=>{const v=document.querySelector('video'); if(v){v.pause(); v.currentTime=t;}},t); await p.waitForTimeout(400); await p.screenshot({path:'cfondo-'+t+'.png'}); }
  await br.close(); })();
