const { chromium } = require('playwright'); const fs=require('fs');
const pages={
 woo:{k:'// בניית חנויות בווקומרס',h:'בניית חנות<br><em>ווקומרס</em>',s:'חנות שנוח לקנות בה ונוח לנהל אותה.',p:'קופה קצרה, סליקה ומשלוחים שמוגדרים נכון',ids:['14','01','15','13','02','16','03','09','10','19','06','08','20','17','05','18']},
 maint:{k:'// תחזוקה חודשית',h:'תחזוקת אתר<br><em>וורדפרס</em>',s:'אני דואג שהאתר ימשיך לעבוד.',p:'אחסון, גיבויים ועדכונים במחיר חודשי קבוע',ids:['02','16','03','09','10','19','06','08','14','01','15','13','20','17','05','18']},
 plug:{k:'// פיתוח בהזמנה אישית',h:'פיתוח תוספים<br><em>לוורדפרס</em>',s:'תוסף שנבנה בדיוק לפי הצורך.',p:'קוד נקי ומאובטח, מחיר קבוע אחרי אפיון',ids:['10','19','06','08','20','17','05','18','14','01','15','13','02','16','03','09']},
 rm:{k:'// דיוור ואוטומציות',h:'הקמה והגדרת<br><em>רב מסר</em>',s:'כדי שהדיוור יעבוד בשבילכם.',p:'חשבון, טפסים, חיבור לאתר ואוטומציות',ids:['20','17','05','18','14','01','15','13','10','19','06','08','02','16','03','09']},
};
(async()=>{ const b=await chromium.launch(); const base=fs.readFileSync('og-tpl.html','utf8');
 for (const [k,v] of Object.entries(pages)) {
  const html=base.replace('@@V@@','A').replace('@@IMGS@@',v.ids.map(i=>`<img src="https://ranshtam.com/wp-content/uploads/rs-w480-${i}.webp">`).join('')).replace('@@K@@',v.k).replace('@@H@@',v.h).replace('@@S@@',v.s).replace('@@P@@',v.p);
  const p=await (await b.newContext({viewport:{width:1200,height:630},deviceScaleFactor:1})).newPage();
  await p.route('https://ranshtam.com/__og',r=>r.fulfill({status:200,contentType:'text/html; charset=utf-8',body:html}));
  await p.goto('https://ranshtam.com/__og',{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(600);
  const m=await p.evaluate(()=>{const t=document.querySelector('.t').getBoundingClientRect(),f=document.querySelector('.f').getBoundingClientRect(),s=document.querySelector('.s'),pp=document.querySelector('.p');const lines=e=>Math.round(e.getBoundingClientRect().height/parseFloat(getComputedStyle(e).lineHeight||40));return {bottom:Math.round(t.bottom),tw:Math.round(Math.max(...[...document.querySelectorAll('.t>*')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width}))),footTop:Math.round(f.top),sH:Math.round(s.getBoundingClientRect().height),pH:Math.round(pp.getBoundingClientRect().height),broken:[...document.images].filter(i=>!i.naturalWidth).length}});
  await p.screenshot({path:`og-${k}.png`}); console.log(k,JSON.stringify(m));
 } await b.close(); })();
