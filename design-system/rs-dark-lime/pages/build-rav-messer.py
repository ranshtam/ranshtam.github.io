import re,json
CK='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8.5l3.2 3.2L13 5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
AR='<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
WA='<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2c0 1.3.9 2.5 1 2.7.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3z"/></svg>'
S='stroke="#4a4e3c" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
T='stroke="#4a4e3c" stroke-width="1.6" stroke-linecap="round"'
D='stroke="#101400" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
L='fill="#CAFC00" stroke="#101400" stroke-width="2"'
def svg(css,body):
    return '<svg class="rs-rm__il" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 510 300" fill="none" aria-hidden="true"><style>.rs-rm__il *{transform-box:fill-box}@media (prefers-reduced-motion:reduce){.rs-rm__il *{animation:none!important}}'+css+'</style><path d="M40 262H470" stroke="#8b907a" stroke-width="2" stroke-dasharray="2 7" stroke-linecap="round"/>'+body+'</svg>'
IL=[
# 1 account setup: window with profile + lists + lime check
svg('.a1{transform-origin:center;animation:rma1 3.4s ease-out infinite}@keyframes rma1{0%,20%{transform:scale(0)}34%{transform:scale(1.2)}42%,86%{transform:scale(1)}100%{transform:scale(0)}}.a2{transform-origin:left center;animation:rma2 3.4s ease-in-out infinite}@keyframes rma2{0%,8%{transform:scaleX(.1)}40%,90%{transform:scaleX(1)}100%{transform:scaleX(.1)}}',
 '<rect x="110" y="56" width="290" height="206" rx="14" fill="#fff" %s/><path d="M110 88h290" %s/><circle cx="128" cy="72" r="3" fill="#8b907a"/><circle cx="140" cy="72" r="3" fill="#8b907a"/><circle cx="152" cy="72" r="3" fill="#8b907a"/>'%(S,S)+
 '<circle cx="162" cy="134" r="22" fill="#ECEEE2" %s/><circle cx="162" cy="128" r="7" %s/><path d="M149 147c3-8 23-8 26 0" %s/>'%(S,T,T)+
 '<path d="M204 124h120M204 142h84" %s/>'%T+
 '<rect x="136" y="180" width="238" height="16" rx="8" fill="#ECEEE2" %s/><rect class="a2" x="139" y="183" width="232" height="10" rx="5" fill="#CAFC00"/>'%S+
 '<path d="M136 220h96M136 238h64" %s/>'%T+
 '<circle class="a1" cx="356" cy="230" r="20" %s/><path class="a1" d="M347 230l7 7 12-14" %s/>'%(L,D)),
# 2 forms + site
svg('.f1{stroke-dasharray:6 8;animation:rmf1 1.2s linear infinite}@keyframes rmf1{to{stroke-dashoffset:-28}}.f2{transform-origin:center;animation:rmf2 3s ease-in-out infinite}@keyframes rmf2{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}',
 '<rect x="60" y="70" width="170" height="192" rx="14" fill="#fff" %s/><path d="M60 100h170" %s/><circle cx="78" cy="85" r="3" fill="#8b907a"/><circle cx="90" cy="85" r="3" fill="#8b907a"/>'%(S,S)+
 '<rect x="80" y="122" width="130" height="22" rx="6" fill="#ECEEE2" %s/><rect x="80" y="156" width="130" height="22" rx="6" fill="#ECEEE2" %s/><rect class="f2" x="80" y="196" width="130" height="26" rx="13" %s/>'%(S,S,L)+
 '<path class="f1" d="M246 166h70" %s/><path d="M306 154l14 12-14 12" %s/>'%(D,D)+
 '<rect x="336" y="96" width="120" height="140" rx="14" fill="#fff" %s/><circle cx="366" cy="130" r="10" fill="#ECEEE2" %s/><path d="M386 126h50M386 138h34" %s/><circle cx="366" cy="166" r="10" fill="#ECEEE2" %s/><path d="M386 162h50M386 174h34" %s/><circle cx="366" cy="202" r="10" %s/><path d="M386 198h50M386 210h34" %s/>'%(S,S,T,S,T,L,T)),
# 3 automations: envelope -> clock -> envelopes
svg('.m1{stroke-dasharray:5 8;animation:rmm1 1.1s linear infinite}@keyframes rmm1{to{stroke-dashoffset:-26}}.m2{transform-origin:center;animation:rmm2 4s linear infinite}@keyframes rmm2{to{transform:rotate(360deg)}}.m3,.m4{animation:rmm3 3.6s ease-in-out infinite}.m4{animation-delay:.5s}@keyframes rmm3{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}',
 '<rect x="56" y="120" width="104" height="76" rx="10" fill="#fff" %s/><path d="M56 132l52 36 52-36" %s/>'%(S,S)+
 '<path class="m1" d="M172 158h44" %s/>'%D+
 '<circle cx="256" cy="158" r="40" fill="#fff" %s/><circle cx="256" cy="158" r="28" %s/><g class="m2"><path d="M256 158v-16" %s/></g><path d="M256 158l11 7" %s/>'%(S,L,D,D)+
 '<path class="m1" d="M308 158h36" %s/>'%D+
 '<g class="m3"><rect x="356" y="84" width="96" height="62" rx="9" fill="#fff" %s/><path d="M356 94l48 30 48-30" %s/></g>'%(S,S)+
 '<g class="m4"><rect x="372" y="170" width="96" height="62" rx="9" fill="#ECEEE2" %s/><path d="M372 180l48 30 48-30" %s/><circle cx="460" cy="172" r="11" %s/></g>'%(S,S,L)),
# 4 help: wrench + chat
svg('.h1{transform-origin:70% 30%;animation:rmh1 3s ease-in-out infinite}@keyframes rmh1{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(10deg)}}.h2,.h3,.h4{transform-origin:center;animation:rmh2 1.4s ease-in-out infinite}.h3{animation-delay:.18s}.h4{animation-delay:.36s}@keyframes rmh2{0%,60%,100%{transform:translateY(0)}30%{transform:translateY(-7px)}}',
 '<path d="M92 70h190a16 16 0 0 1 16 16v64a16 16 0 0 1-16 16H146l-26 24v-24H92a16 16 0 0 1-16-16V86a16 16 0 0 1 16-16z" fill="#fff" %s/><path d="M102 104h150M102 126h96" %s/>'%(S,T)+
 '<path d="M250 180h150a16 16 0 0 1 16 16v40a16 16 0 0 1-16 16h-22v18l-22-18H250a16 16 0 0 1-16-16v-40a16 16 0 0 1 16-16z" %s/><circle class="h2" cx="296" cy="216" r="6" fill="#101400"/><circle class="h3" cx="324" cy="216" r="6" fill="#101400"/><circle class="h4" cx="352" cy="216" r="6" fill="#101400"/>'%L+
 '<g class="h1"><path d="M436 74a26 26 0 0 0-30 34l-52 52a12 12 0 0 0 17 17l52-52a26 26 0 0 0 34-30l-16 16-14-4-4-14z" fill="#fff" %s/></g>'%S),
]
cards=[('הקמה והגדרת חשבון','פותחים חשבון, מגדירים את פרטי השולח ובונים את הרשימות הראשונות, כדי שאפשר יהיה להתחיל לשלוח בלי להסתבך.'),
       ('טפסים וחיבור לאתר','טופס הרשמה שמחובר לאתר שלכם, בוורדפרס, באלמנטור או בחנות ווקומרס, כך שכל פנייה נכנסת ישר לרשימה הנכונה.'),
       ('אוטומציות וסדרות מסרים','מסרים שנשלחים לבד בזמן הנכון, סדרת מסרים למצטרפים חדשים, ותיוג לפי מה שהלקוח עשה.'),
       ('עזרה שוטפת ותיקון תקלות','נתקעתם באמצע? אפשר לקבוע עזרה נקודתית על מה שלא עובד, בלי להתחייב להמשך.')]
steps=[('שיחה קצרה','מבינים מה כבר קיים בחשבון, מה לא עובד ומה אתם רוצים שיקרה.'),('הצעת מחיר','מקבלים הצעה לפי היקף העבודה, לפני שמתחילים.'),('ביצוע ובדיקה','אני מגדיר, מחבר ובודק שהכול עובד כמו שצריך.')]
faq=[('כמה זה עולה?','המחיר תלוי בהיקף העבודה. אחרי שיחה קצרה תקבלו הצעת מחיר, לפני שמתחילים לעבוד.'),
     ('יש לי כבר חשבון פעיל ברב מסר. אפשר לעזור גם בזה?','כן. אפשר לסדר חשבון קיים, לחבר אותו לאתר או לבנות בו אוטומציות.'),
     ('אני צריך עזרה רק בדבר אחד. זה אפשרי?','כן. אפשר לקבוע עזרה נקודתית על בעיה אחת, בלי התחייבות להמשך.'),
     ('עוד אין לי חשבון ברב מסר. מה עושים?','אפשר לפתוח חשבון דרך ההטבה שלי ולקבל חודש התנסות חינם, ואז אני מקים ומגדיר אותו יחד איתכם.'),
     ('האם זה שירות של רב מסר?','לא. זה שירות עצמאי שלי. רב מסר היא מערכת של חברה אחרת, ואני עוזר לעסקים להקים ולהגדיר אותה.')]
ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]},ensure_ascii=False,separators=(',',':'))
css='''
.rs-rm{--nos:"Nostela FS",Talent,Arial,sans-serif;--tal:Talent,"Segoe UI",Arial,sans-serif;background:#101400;color:#fff;font-family:var(--tal);direction:rtl;overflow:hidden}
.rs-rm *{box-sizing:border-box}
.rs-rm__in{max-width:1240px;margin:0 auto;padding:0 40px}
.rs-rm h1,.rs-rm h2,.rs-rm h3,.rs-rm p{margin:0;padding:0}
.rs-rm [data-rv]{opacity:0;transform:translateY(24px);transition:opacity .8s cubic-bezier(.2,.8,.2,1),transform .8s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--d,0)*90ms)}
.rs-rm [data-rv].is-in{opacity:1;transform:none}
.rs-rm__hero{position:relative;padding:70px 0 90px;text-align:center;background:radial-gradient(60% 70% at 50% 0,rgba(202,252,1,.16),rgba(202,252,1,0) 70%)}
.rs-rm__k{display:inline-flex;align-items:center;gap:9px;font-size:15px;font-weight:600;color:#fff;margin-bottom:18px}
.rs-rm__k::before{content:"";width:8px;height:8px;border-radius:50%;background:#CAFC01;box-shadow:0 0 0 4px rgba(202,252,1,.18)}
.rs-rm__k b{color:#CAFC01;font-weight:600}
.rs-rm h1{font-family:var(--nos);font-weight:500;font-size:clamp(30px,4vw,56px);line-height:1.12;color:#fff}
.rs-rm__sub{max-width:720px;margin:20px auto 0!important;font-size:clamp(16px,1.25vw,19px);line-height:1.7;color:#c9cdbb}
.rs-rm__cta{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin-top:34px}
.rs-rm a.rs-rm__b,.rs-rm a.rs-rm__b:visited{display:inline-flex;align-items:center;gap:10px;height:54px;padding:0 30px;border-radius:999px;font-family:var(--tal);font-size:16.5px;font-weight:700;text-decoration:none;transition:transform .2s,box-shadow .2s,background .2s,border-color .2s}
.rs-rm a.rs-rm__b--p,.rs-rm a.rs-rm__b--p:visited{background:linear-gradient(180deg,#e6ff5c,#CAFC01);color:#101400;box-shadow:0 5px 0 #7f9d00,0 16px 30px rgba(202,252,1,.22),inset 0 1px 0 rgba(255,255,255,.6)}
.rs-rm a.rs-rm__b--p:hover{transform:translateY(-2px);color:#101400}
.rs-rm a.rs-rm__b--g,.rs-rm a.rs-rm__b--g:visited{border:1px solid rgba(255,255,255,.26);color:#fff;background:rgba(255,255,255,.04)}
.rs-rm a.rs-rm__b--g:hover{border-color:rgba(202,252,1,.6);color:#fff;transform:translateY(-2px)}
.rs-rm__b svg{width:17px;height:17px}
.rs-rm__isle{background:#ECEEE2;border-radius:44px;margin:0 14px 76px;padding:84px 0 70px}
.rs-rm__head{max-width:780px;margin:0 auto 46px;text-align:center}
.rs-rm h2{font-family:var(--nos);font-weight:500;font-size:clamp(25px,2.9vw,42px);line-height:1.15;color:#fff}
.rs-rm h2 em{font-style:normal;color:#CAFC01}
.rs-rm__isle h2{color:#101400}
.rs-rm__lead{margin-top:16px!important;font-size:clamp(16px,1.2vw,18px);line-height:1.7;color:#c9cdbb}
.rs-rm__isle .rs-rm__lead{color:#4a4e3c}
.rs-rm__cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.rs-rm__card{background:#fff;border:1px solid rgba(16,20,0,.08);border-radius:24px;padding:26px 26px 30px;box-shadow:0 20px 44px rgba(16,20,0,.09)}
.rs-rm__il{display:block;width:100%;max-width:218px;height:auto;margin:6px auto 22px}
.rs-rm__card h3{font-family:var(--tal);font-weight:900;font-size:21px;line-height:1.25;color:#101400}
.rs-rm__card p{margin-top:10px;font-size:16px;line-height:1.65;color:#4a4e3c}
.rs-rm__sec{padding:20px 0 96px}
.rs-rm__why{display:grid;grid-template-columns:1.05fr .95fr;gap:56px;align-items:center}
.rs-rm__why p{font-size:clamp(16px,1.2vw,18px);line-height:1.75;color:#c9cdbb;margin-top:18px}
.rs-rm__pts{list-style:none;margin:0;padding:30px 32px;border-radius:26px;background:linear-gradient(180deg,rgba(255,255,255,.065),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.13);display:flex;flex-direction:column;gap:18px}
.rs-rm__pts li{display:flex;align-items:flex-start;gap:14px;font-size:17px;line-height:1.55;color:#fff}
.rs-rm__pts i{flex:none;width:26px;height:26px;border-radius:8px;background:linear-gradient(180deg,#e6ff5c,#CAFC01);color:#101400;display:grid;place-items:center;margin-top:1px}
.rs-rm__pts i svg{width:14px;height:14px}
.rs-rm__steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;counter-reset:s}
.rs-rm__step{position:relative;padding:30px 28px 32px;border-radius:24px;background:linear-gradient(180deg,rgba(255,255,255,.065),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.13)}
.rs-rm__n{font-family:var(--nos);font-weight:500;font-size:44px;line-height:1;color:transparent;-webkit-text-stroke:1.4px #CAFC01;display:block;margin-bottom:18px;direction:ltr;text-align:right}
.rs-rm__step h3{font-family:var(--tal);font-weight:900;font-size:21px;color:#fff}
.rs-rm__step p{margin-top:10px;font-size:16px;line-height:1.65;color:#c9cdbb}
.rs-rm__gift{display:grid;grid-template-columns:1fr minmax(0,440px);gap:44px;align-items:center;padding:40px 44px;border-radius:28px;background:radial-gradient(80% 140% at 100% 0,rgba(202,252,1,.2),rgba(202,252,1,0) 60%),linear-gradient(180deg,rgba(255,255,255,.07),rgba(255,255,255,.02));border:1px solid rgba(202,252,1,.4)}
.rs-rm__gift h2{font-size:clamp(22px,2.3vw,34px)}
.rs-rm__gt p{margin-top:14px;font-size:17px;line-height:1.65;color:#c9cdbb}
.rs-rm__gl{list-style:none;margin:22px 0 0;padding:0;display:flex;flex-direction:column;gap:12px}
.rs-rm__gl li{display:flex;align-items:center;gap:12px;font-size:16.5px;color:#fff}
.rs-rm__gl i{flex:none;width:24px;height:24px;border-radius:7px;background:linear-gradient(180deg,#e6ff5c,#CAFC01);color:#101400;display:grid;place-items:center}
.rs-rm__gl i svg{width:13px;height:13px}
.rs-rm__gf{padding:26px 26px 22px;border-radius:22px;background:rgba(16,20,0,.72);border:1px solid rgba(255,255,255,.14);box-shadow:0 24px 60px rgba(0,0,0,.4)}
.rs-rm__gf small{display:block;margin-top:14px;font-size:13px;line-height:1.55;color:#a9af98;text-align:center}
.rs-rm .responder-partner-form{--responder-accent:#CAFC01;--responder-accent-hover:#e6ff5c;--responder-error:#ff8f80;--responder-text:#fff;--responder-label:#c9cdbb;--responder-border:rgba(255,255,255,.2);--responder-field-bg:rgba(255,255,255,.05);--responder-radius:12px;--responder-gap:12px;--responder-field-height:50px;--responder-font:Talent,"Segoe UI",Arial,sans-serif;max-width:none;margin:0}
.rs-rm .responder-partner-form label{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.rs-rm .responder-partner-form input[type="text"],.rs-rm .responder-partner-form input[type="tel"],.rs-rm .responder-partner-form input[type="email"]{border-radius:12px!important;background:rgba(255,255,255,.05)!important;color:#fff!important;font-family:Talent,"Segoe UI",Arial,sans-serif}
.rs-rm .responder-partner-form input[type="text"]:focus,.rs-rm .responder-partner-form input[type="tel"]:focus,.rs-rm .responder-partner-form input[type="email"]:focus{background:rgba(255,255,255,.08)!important}
.rs-rm .responder-partner-form input::placeholder{color:#8c9474}
.rs-rm .responder-partner-form .responder-placeholder{color:#8c9474}
.rs-rm .responder-partner-form input:hover:not(:disabled){border-color:rgba(255,255,255,.38)}
.rs-rm .responder-partner-form input:focus{border-color:#CAFC01;box-shadow:0 0 0 3px rgba(202,252,1,.18)}
.rs-rm .responder-partner-form input.responder-invalid:focus{box-shadow:0 0 0 3px rgba(255,143,128,.2)}
.rs-rm .responder-partner-form input:disabled{background:rgba(255,255,255,.03);color:#8c9474}
.rs-rm .responder-partner-form input:-webkit-autofill{-webkit-text-fill-color:#fff;box-shadow:0 0 0 40px #1a1f0c inset;caret-color:#fff}
.rs-rm .responder-partner-form button[type="submit"]{min-height:54px;border-radius:999px;color:#101400;background:linear-gradient(180deg,#e6ff5c,#CAFC01);border:0;font-size:17px;box-shadow:0 5px 0 #7f9d00,0 16px 30px rgba(202,252,1,.2),inset 0 1px 0 rgba(255,255,255,.6);transition:transform .2s}
.rs-rm .responder-partner-form button[type="submit"]:hover{transform:translateY(-2px);color:#101400}
.rs-rm .responder-partner-form button[type="submit"]:disabled{opacity:.6;transform:none}
.rs-rm__faq{max-width:860px;margin:0 auto;display:flex;flex-direction:column;gap:12px}
.rs-rm details{border-radius:18px;background:linear-gradient(180deg,rgba(255,255,255,.06),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.13);transition:border-color .25s}
.rs-rm details[open]{border-color:rgba(202,252,1,.45)}
.rs-rm summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:16px;padding:20px 24px;font-size:18px;font-weight:700;color:#fff}
.rs-rm summary::-webkit-details-marker{display:none}
.rs-rm summary::after{content:"+";flex:none;width:32px;height:32px;border-radius:50%;border:1px solid rgba(255,255,255,.25);display:grid;place-items:center;font-size:20px;font-weight:400;line-height:1;transition:background .25s,color .25s,border-color .25s}
.rs-rm details[open] summary::after{content:"\\2212";background:#CAFC01;border-color:#CAFC01;color:#101400}
.rs-rm details p{padding:0 24px 22px;font-size:16.5px;line-height:1.7;color:#c9cdbb}
.rs-rm details a{color:#CAFC01}
.rs-rm__note{max-width:860px;margin:26px auto 0!important;text-align:center;font-size:14px;line-height:1.6;color:#8c9474}
@media (max-width:1000px){.rs-rm__gift{grid-template-columns:1fr}.rs-rm__cards{grid-template-columns:1fr 1fr}.rs-rm__why{grid-template-columns:1fr;gap:30px}}
@media (max-width:767px){.rs-rm__in{padding:0 16px}.rs-rm__hero{padding:34px 0 56px}.rs-rm h1{font-size:clamp(26px,7.6vw,31px);text-wrap:balance}.rs-rm h2{font-size:clamp(20px,5.6vw,24px);line-height:1.25;text-wrap:balance}.rs-rm a.rs-rm__b{height:50px;padding:0 24px;font-size:15.5px}.rs-rm__isle{border-radius:28px;margin:0 8px 48px;padding:52px 0 36px}.rs-rm__head{margin-bottom:30px}.rs-rm__cards{grid-template-columns:1fr;gap:14px}.rs-rm__il{max-width:250px}.rs-rm__sec{padding:10px 0 60px}.rs-rm__steps{grid-template-columns:1fr;gap:14px}.rs-rm__gift{grid-template-columns:1fr;gap:26px;padding:26px 18px}.rs-rm__gf{padding:20px 16px 18px}.rs-rm summary{font-size:16.5px;padding:17px 18px}.rs-rm details p{padding:0 18px 18px}.rs-rm__pts{padding:22px 20px}}
@media (prefers-reduced-motion:reduce){.rs-rm [data-rv]{opacity:1;transform:none;transition:none}}
'''
css=''.join(l.strip() for l in css.strip().split('\n'))
html='<!--rs-raw-->\n<div class="rs-rm" dir="rtl">\n<style>@font-face{font-family:"Nostela FS";font-weight:500;font-style:normal;font-display:swap;src:url(https://ranshtam.com/wp-content/uploads/fonts/Nostela_Fs-Medium.woff2) format("woff2")}body.page-template-elementor_header_footer:has(.rs-rm){background:#101400}'+css+'</style>\n'
html+='<section class="rs-rm__hero"><div class="rs-rm__in"><p class="rs-rm__k"><b>//</b> רב מסר</p><h1>הקמה והגדרת רב מסר.</h1><p class="rs-rm__sub">מקימים את החשבון, מחברים אותו לאתר ובונים את האוטומציות, כדי שהדיוור יעבוד בשבילכם ולא תצטרכו להילחם במערכת.</p><div class="rs-rm__cta"><a class="rs-rm__b rs-rm__b--p" href="#contact">לתיאום שיחה'+AR+'</a><a class="rs-rm__b rs-rm__b--g" href="https://wa.me/972527460037" target="_blank" rel="noopener">'+WA+'שאלה מהירה בוואטסאפ</a></div></div></section>\n'
html+='<section class="rs-rm__isle"><div class="rs-rm__in"><div class="rs-rm__head" data-rv><h2>המערכת חזקה. צריך שמישהו יגדיר אותה נכון.</h2><p class="rs-rm__lead">הרבה בעלי עסקים פותחים חשבון ונתקעים בדרך. אלה הדברים שאני עושה עבורם.</p></div><div class="rs-rm__cards">'+''.join('<article class="rs-rm__card" data-rv style="--d:%d">%s<h3>%s</h3><p>%s</p></article>'%(i,IL[i],t,p) for i,(t,p) in enumerate(cards))+'</div></div></section>\n'
html+='<section class="rs-rm__sec"><div class="rs-rm__in rs-rm__why"><div data-rv><h2>מכיר את המערכת לעומק, <em>וגם בונה את האתר.</em></h2><p>אני מכיר את רב מסר מעבודה יומיומית איתה, ויודע איפה משתמשים נתקעים בדרך כלל. ובגלל שאני גם בונה אתרים וחנויות, החיבור בין האתר למערכת הדיוור נעשה באותן ידיים.</p></div><ul class="rs-rm__pts" data-rv style="--d:1"><li><i>'+CK+'</i>מענה אישי ממני, בלי מוקד ובלי המתנה</li><li><i>'+CK+'</i>עבודה על החשבון שלכם, לפי מה שהעסק צריך</li><li><i>'+CK+'</i>חיבור לאתר וורדפרס או לחנות ווקומרס</li></ul></div></section>\n'
html+='<section class="rs-rm__sec"><div class="rs-rm__in"><div class="rs-rm__head" data-rv><h2>איך זה עובד.</h2></div><div class="rs-rm__steps">'+''.join('<div class="rs-rm__step" data-rv style="--d:%d"><span class="rs-rm__n">0%d</span><h3>%s</h3><p>%s</p></div>'%(i,i+1,t,p) for i,(t,p) in enumerate(steps))+'</div></div></section>\n'
html+='<section class="rs-rm__sec" id="trial"><div class="rs-rm__in"><div class="rs-rm__gift" data-rv><div class="rs-rm__gt"><h2>עוד אין לכם חשבון ברב מסר?</h2><p>ממלאים כאן את הפרטים ופותחים חשבון עם חודש התנסות חינם. את ההרשמה משלימים באתר של רב מסר.</p><ul class="rs-rm__gl"><li><i>'+CK+'</i>חודש התנסות חינם</li><li><i>'+CK+'</i>ההרשמה ישירות מול רב מסר</li></ul></div><div class="rs-rm__gf"><form class="responder-partner-form" dir="rtl" novalidate onsubmit="return false"><div class="responder-field"><label for="responder-first">שם פרטי</label><input type="text" id="responder-first" name="first" placeholder="שם פרטי" maxlength="20" autocomplete="given-name" /><span class="responder-error" data-responder-error="first" style="display:none"></span></div><div class="responder-field"><label for="responder-last">שם משפחה</label><input type="text" id="responder-last" name="last" placeholder="שם משפחה" maxlength="20" autocomplete="family-name" /><span class="responder-error" data-responder-error="last" style="display:none"></span></div><div class="responder-field"><label for="responder-phone">מספר טלפון</label><input type="tel" id="responder-phone" name="phone" placeholder="מספר טלפון" maxlength="20" autocomplete="tel" /><span class="responder-error" data-responder-error="phone" style="display:none"></span></div><div class="responder-field"><label for="responder-email">כתובת דוא"ל</label><input type="email" id="responder-email" name="email" placeholder="כתובת דואר אלקטרוני אליה תשלח הודעת אימות" maxlength="100" autocomplete="email" /><span class="responder-error" data-responder-error="email" style="display:none"></span></div><div class="responder-submit"><input type="hidden" name="pid" value="2431" /><button type="submit">צור חשבון התנסות</button><span class="responder-error" data-responder-error="form" style="display:none"></span></div></form><small>הפרטים נשלחים לרב מסר לצורך פתיחת החשבון. גילוי נאות, זו הרשמה דרך קישור שותפים.</small></div></div></div></section>\n'
html+='<section class="rs-rm__sec"><div class="rs-rm__in"><div class="rs-rm__head" data-rv><h2>מה ששואלים לפני שמתחילים.</h2></div><div class="rs-rm__faq">'+''.join('<details%s><summary>%s</summary><p>%s</p></details>'%(' open' if i==0 else '',q,(a.replace('ההטבה שלי','<a href="#trial">ההטבה שלי</a>') if 'ההטבה שלי' in a else a)) for i,(q,a) in enumerate(faq))+'</div></div><div class="rs-rm__ld"><script type="application/ld+json">'+ld+'</script></div></section>\n'
html+='<script nowprocket data-nowprocket="1">(function(){var r=document.querySelector(".rs-rm");if(!r)return;var rv=[].slice.call(r.querySelectorAll("[data-rv]"));if("IntersectionObserver" in window){var io=new IntersectionObserver(function(en){en.forEach(function(e){if(e.isIntersecting){e.target.classList.add("is-in");io.unobserve(e.target);}});},{threshold:.12});rv.forEach(function(el){io.observe(el);});}else{rv.forEach(function(el){el.classList.add("is-in");});}var pf=r.querySelector(".responder-partner-form");if(pf){var ro="https://welcome.responder"+".live/partners/responder-signup";var lk=document.createElement("link");lk.rel="stylesheet";lk.href=ro+".css";document.head.appendChild(lk);var sc=document.createElement("script");sc.src=ro+".js";sc.setAttribute("data-nowprocket","1");document.head.appendChild(sc);pf.addEventListener("submit",function(){window.dataLayer=window.dataLayer||[];(function(){window.dataLayer.push(arguments);})("event","trial_signup_click",{page_path:location.pathname});},true);}})();</script>\n'
html+='</div>\n'
# contact form (same component as the homepage, posting to the same Elementor form)
c=open('../hero14/contact.html',encoding='utf8').read()
def rep(s,a,b):
    assert s.count(a)==1,(a[:50],s.count(a)); return s.replace(a,b)
c=rep(c,'בואו נדבר על <em>החנות שלכם.</em>','בואו נדבר על <em>הדיוור שלכם.</em>')
c=rep(c,"ref:'home'","ref:'rav-messer'")
c=rep(c,'כמה מילים על החנות (לא חובה)','כמה מילים על מה שאתם צריכים (לא חובה)')
m=re.search(r'<div class="rs-ct__opts">.*?</div></div>',c,re.S); assert m
opts=['הקמת חשבון','חיבור לאתר','אוטומציות ומסרים','עזרה נקודתית']
chips='<div class="rs-ct__opts is-chips">'+''.join('<label class="rs-ct__opt"><input type="radio" name="rs-ct-int" value="רב מסר, %s"><span>%s</span></label>'%(o,o) for o in opts)+'</div></div>'
c=c[:m.start()]+chips+c[m.end():]
html+=c
html=re.sub(r'\n\s*\n+','\n',html)
assert '&&' not in html
open('page.html','w',encoding='utf8').write(html); print('page bytes',len(html))
