const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{ const b=await chromium.launch(); const base=fs.readFileSync('og.html','utf8');
 const ids=['14','01','15','13','02','16','03','09','10','19','06','08','20','17','05','18'];
 for (const v of ['A','B']) {
  const imgs=ids.map(i=>`<img src="https://ranshtam.com/wp-content/uploads/rs-w480-${i}.webp">`).join('');
  const html=base.replace('@@V@@',v).replace('@@IMGS@@',imgs);
  const p=await (await b.newContext({viewport:{width:1200,height:630},deviceScaleFactor:1})).newPage();
  await p.route('https://ranshtam.com/__og',r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html}));
  await p.goto('https://ranshtam.com/__og',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
  await p.screenshot({path:`og-${v}.png`}); console.log(v,await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).length+' broken'));
 } await b.close(); })();
