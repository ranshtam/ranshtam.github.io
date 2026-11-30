import re,json
H='../hero14/'
mail=open(H+'.mail.txt').read().strip()
ROOT='https://ranshtam.com/'
def absol(s):
    s=s.replace('href="#projects"','href="%sprojects/"'%ROOT)
    return re.sub(r'href="#([a-z]+)"',lambda m:'href="%s#%s"'%(ROOT,m.group(1)),s)
# ---- header
h=open(H+'header.html',encoding='utf8').read()
def rep(s,a,b,n=1):
    assert s.count(a)==n,(a[:60],s.count(a)); return s.replace(a,b)
h=rep(h,'<div class="rs-hd" dir="rtl">','<div class="rs-hd rs-hd--g" dir="rtl">')
h=rep(h,'href="#check" data-s="check"','href="%s#contact" data-s="form"'%ROOT,2)
h=absol(h)
h=rep(h,'<a class="rs-hd__skip" href="%s#content">'%ROOT,'<a class="rs-hd__skip" href="#content">')
h=rep(h,'</style>','''  .rs-hd--g .rs-hd__bar{background:rgba(16,20,0,.93)}
    .rs-hd-sp{height:92px;background:#101400}
    #form,#reviews,#packages,#content{scroll-margin-top:96px}
    .elementor-location-header{display:none!important}
    @media (max-width:980px){.rs-hd-sp{height:76px}}
  </style>''')
h=rep(h,"lastY=window.pageYOffset, raf=0, lock=0, act='';","lastY=window.pageYOffset, raf=0, lock=0, act='', gAct=location.pathname.indexOf('/projects')===0?'projects':'';")
h=rep(h,"      setAct(cur);\n    }","      if(!cur)cur=gAct;\n      setAct(cur);\n    }")
h=h.rstrip()+'\n<div class="rs-hd-sp" aria-hidden="true"></div><div id="content" tabindex="-1" class="rs-skip-target"></div>\n'
open('g-header.html','w',encoding='utf8').write(h)
# ---- footer + whatsapp
f=open(H+'footer.tpl.html',encoding='utf8').read().replace('@@MAIL@@',mail)
f=absol(f)
f=rep(f,'</style>','  .elementor-location-footer{display:none!important}\n  </style>')
w=open(H+'wa.html',encoding='utf8').read()
open('g-footer.html','w',encoding='utf8').write(f.rstrip()+'\n'+w)
for n in ['g-header.html','g-footer.html']:
    t=open(n,encoding='utf8').read(); assert 'RS_HTML_9X' not in t; print(n,len(t),'local anchors left:',re.findall(r'href="#[a-z]*"',t))
c=open(H+'contact.html',encoding='utf8').read()
assert 'RS_HTML_9X' not in c
open('g-contact.html','w',encoding='utf8').write(c)
# ---- php snippet
php='''/**
 * RS Global Header & Footer (RS Dark Lime), 2026-11-27.
 * Prints the new header before the Elementor header location and the new footer + WhatsApp button
 * after the Elementor footer location, and hides the old ones with CSS.
 * The homepage is a canvas page that already carries its own header and footer, so it is skipped.
 * To roll back: deactivate this snippet. Nothing else was changed.
 */
/* WP Rocket "Remove Unused CSS" strips inline <style> blocks and serves CSS it stored earlier; keep ours. */
/* Keep the Rav Messer partner form stylesheet out of Remove Unused CSS: its state classes are added by script. */
add_filter( 'rocket_rucss_external_exclusions', function ( $list ) {
	$list   = (array) $list;
	$list[] = 'welcome.responder.live';
	return $list;
} );
add_filter( 'rocket_rucss_inline_content_exclusions', function ( $list ) {
	$list   = (array) $list;
	$list[] = '.rs-hd{';
	$list[] = '.rs-ft{';
	$list[] = '.rs-waf{';
	$list[] = '.rs-ct{';
	$list[] = '.rs-b{';
	$list[] = 'rs-uw-pos:';
	$list[] = '.rs-rm{';
	$list[] = '.rs-rel{';
	$list[] = '.rs-toc{';
	$list[] = 'rs-skin:';
	return $list;
} );
function rs_global_chrome_skip() {
	if ( is_admin() || is_front_page() ) {
		return true;
	}
	if ( isset( $_GET['elementor-preview'] ) || isset( $_GET['elementor_library'] ) ) {
		return true;
	}
	return false;
}
/* Elementor's canvas template prints the viewport tag after wp_head, i.e. after the inline CSS and the image preload. Print it first so responsive preloads pick the right image. */
add_action( 'wp_head', function () {
	if ( is_admin() || ! is_front_page() ) {
		return;
	}
	echo '<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />' . "\n";
}, 0 );
add_action( 'wp_head', function () {
	if ( is_admin() || isset( $_GET['elementor-preview'] ) ) {
		return;
	}
	echo '<style id="rs-uw-pos">/* rs-uw-pos: UserWay button bottom-left on every screen. UserWay pins top inline with !important, so it is moved with translate, which it does not set. */.userway_buttons_wrapper{translate:0 calc(50vh - 45px - env(safe-area-inset-bottom))!important;translate:0 calc(50dvh - 45px - env(safe-area-inset-bottom))!important;transition:opacity .2s ease}.userway_buttons_wrapper .uai{border-radius:50%!important;box-shadow:0 0 0 1px rgba(202,252,1,.4),0 6px 16px rgba(0,0,0,.35)!important}html:has(.rs-hd.is-open) .userway_buttons_wrapper{opacity:0;pointer-events:none}@media (max-width:767px){.userway_buttons_wrapper{translate:0 calc(50vh - 32px - env(safe-area-inset-bottom))!important;translate:0 calc(50dvh - 32px - env(safe-area-inset-bottom))!important;scale:.875!important;transform-origin:left bottom!important}}</style>' . "\n";
}, 99 );
add_action( 'wp_head', function () {
	if ( rs_global_chrome_skip() || ! is_page( 25949 ) ) {
		return;
	}
	echo '<link rel="preload" as="image" fetchpriority="high" href="https://ranshtam.com/wp-content/uploads/rs-hs-05-d-720.webp" imagesrcset="https://ranshtam.com/wp-content/uploads/rs-hs-05-d-720.webp 720w, https://ranshtam.com/wp-content/uploads/rs-hs-05-d.webp 1440w" imagesizes="(max-width:767px) 72vw, 560px">' . "\n";
}, 2 );
add_action( 'wp_head', function () {
	if ( rs_global_chrome_skip() || ! is_page( array( 25384, 25949, 25919 ) ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
<style id="rs-skin">
@@SKIN@@
</style>
RS_HTML_9X;
}, 99 );
add_action( 'wp_head', function () {
	if ( rs_global_chrome_skip() ) {
		return;
	}
	if ( ! ( is_singular( 'post' ) || is_post_type_archive( 'projects' ) || is_category() || is_tag() || is_search() || is_page( array( 24531, 24385, 24272, 21338 ) ) ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
<style id="rs-skin2">
@@SKIN2@@
</style>
RS_HTML_9X;
}, 99 );
add_action( 'wp_head', function () {
	if ( rs_global_chrome_skip() ) {
		return;
	}
	if ( is_page( 25949 ) ) {
		echo '<script type="application/ld+json" class="rs-service-ld">{"@context":"https://schema.org","@type":"Service","@id":"https://ranshtam.com/woocommerce-store/#service","name":"בניית חנות ווקומרס","serviceType":"בניית חנות ווקומרס","description":"בניית חנות ווקומרס בוורדפרס ואלמנטור. קופה קצרה, סליקה ומשלוחים שמוגדרים נכון, מהירות במובייל והדרכה לניהול עצמאי. הצעת מחיר קבועה מראש.","url":"https://ranshtam.com/woocommerce-store/","provider":{"@id":"https://ranshtam.com/#organization"},"areaServed":{"@type":"Country","name":"Israel"}}</script>' . "\n";
	}
	if ( is_page( 25384 ) ) {
		echo '<script type="application/ld+json" class="rs-service-ld">{"@context":"https://schema.org","@type":"Service","@id":"https://ranshtam.com/wp-maintenance/#service","name":"תחזוקת אתר וורדפרס","serviceType":"תחזוקת אתר וורדפרס","description":"תחזוקת אתר וורדפרס במחיר חודשי קבוע: אחסון מהיר, גיבויים, עדכונים עם בדיקה, ניטור אבטחה ורישיונות Pro כלולים. מ־490 ₪ לחודש, מענה תוך יום עסקים.","url":"https://ranshtam.com/wp-maintenance/","provider":{"@id":"https://ranshtam.com/#organization"},"areaServed":{"@type":"Country","name":"Israel"},"offers":[{"@type":"Offer","name":"תחזוקה","url":"https://ranshtam.com/wp-maintenance/#packages","price":"490","priceCurrency":"ILS","priceSpecification":{"@type":"UnitPriceSpecification","price":"490","priceCurrency":"ILS","unitText":"חודש","valueAddedTaxIncluded":true}},{"@type":"Offer","name":"ניהול אתר","url":"https://ranshtam.com/wp-maintenance/#packages","price":"990","priceCurrency":"ILS","priceSpecification":{"@type":"UnitPriceSpecification","price":"990","priceCurrency":"ILS","unitText":"חודש","valueAddedTaxIncluded":true}}]}</script>' . "\n";
	}
	if ( is_page( 26315 ) ) {
		echo '<script type="application/ld+json" class="rs-service-ld">{"@context":"https://schema.org","@type":"Service","@id":"https://ranshtam.com/rav-messer/#service","name":"הקמה והגדרת רב מסר","serviceType":"הקמה והגדרת רב מסר","description":"הקמת חשבון רב מסר, טפסים וחיבור לאתר, אוטומציות וסדרות מסרים, ועזרה נקודתית כשנתקעים. הצעת מחיר אחרי שיחה קצרה.","url":"https://ranshtam.com/rav-messer/","provider":{"@id":"https://ranshtam.com/#organization"},"areaServed":{"@type":"Country","name":"Israel"}}</script>' . "\n";
	}
	if ( is_page( 25919 ) ) {
		echo '<script type="application/ld+json" class="rs-service-ld">{"@context":"https://schema.org","@type":"Service","@id":"https://ranshtam.com/wordpress-plugin-development/#service","name":"פיתוח תוספים לוורדפרס","serviceType":"פיתוח תוספים לוורדפרס","description":"פיתוח תוספים לוורדפרס ולווקומרס, שנבנים בדיוק לפי הצורך של העסק. קוד נקי ומאובטח, חיבור למערכות חיצוניות ומחיר קבוע מראש אחרי אפיון.","url":"https://ranshtam.com/wordpress-plugin-development/","provider":{"@id":"https://ranshtam.com/#organization"},"areaServed":{"@type":"Country","name":"Israel"}}</script>' . "\n";
	}
}, 30 );
/* The old Elementor header/footer templates are replaced by ours; drop their markup instead of only hiding it. */
/* Lead and click events for Google Analytics. Pushes to dataLayer, so it works even before gtag.js has loaded. No personal data is sent. */
add_action( 'wp_footer', function () {
	if ( is_admin() || isset( $_GET['elementor-preview'] ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
<script nowprocket data-nowprocket="1" id="rs-ga-events">(function(){window.dataLayer=window.dataLayer||[];function g(){window.dataLayer.push(arguments);}var lastH='',lastT=0;function where(a){var m=[['.rs-hd__panel','menu'],['.rs-hd','header'],['.rs-waf','floating'],['.rs-ft','footer'],['.rs-ct','form'],['.rs-hero','hero'],['.rs-hs','hero'],['.rs-audit','audit'],['.rs-leak','funnel'],['.rs-faq','faq'],['.rs-b','sections']],i;for(i=0;i<m.length;i++){if(a.closest(m[i][0]))return m[i][1];}return 'content';}document.addEventListener('click',function(e){var t=e.target;if(!t||!t.closest)return;var a=t.closest('a');if(!a)return;var h=a.getAttribute('href')||'',p={link_location:where(a),page_path:location.pathname};var now=Date.now();if(h===lastH){if(now-lastT<1500)return;}lastH=h;lastT=now;if(/wa\.me|whatsapp\.com/i.test(h)){g('event','whatsapp_click',p);return;}if(/^tel:/i.test(h)){g('event','phone_click',p);return;}if(/#(contact|form|check)$/i.test(h)){p.link_text=(a.textContent||'').replace(/\s+/g,' ').trim().slice(0,40);g('event','cta_click',p);}},true);window.addEventListener('rs:lead',function(e){var d=e.detail||{};g('event','generate_lead',{form_location:location.pathname,interest:d.interest||''});});})();</script>
RS_HTML_9X;
	echo "\n";
}, 60 );
/* The 404 page is a canvas template with no header/footer location: give it the site header, footer and WhatsApp button. */
add_action( 'elementor/page_templates/canvas/before_content', function () {
	if ( ! is_404() ) {
		return;
	}
	echo <<<'RS_HTML_9X'
@@HEADER@@
RS_HTML_9X;
}, 5 );
add_action( 'elementor/page_templates/canvas/after_content', function () {
	if ( ! is_404() ) {
		return;
	}
	echo <<<'RS_HTML_9X'
@@FOOTER@@
RS_HTML_9X;
}, 50 );
/* Related posts on service pages, a store-service pointer on store projects, a projects link on the thank-you page, and a table of contents on long posts. */
add_action( 'wp_head', function () {
	if ( rs_global_chrome_skip() ) {
		return;
	}
	if ( ! ( is_page( array( 25949, 25384, 25919 ) ) || is_singular( 'projects' ) ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
<style id="rs-rel">.rs-rel{background:#101400;padding:10px 0 80px;font-family:Talent,"Segoe UI",Arial,sans-serif;direction:rtl}.rs-rel *{box-sizing:border-box}.rs-rel__in{max-width:1240px;margin:0 auto;padding:0 40px}.rs-rel h2.rs-rel__h{font-family:"Nostela FS",Talent,sans-serif;font-weight:500;font-size:clamp(22px,2.3vw,32px);line-height:1.2;color:#fff;margin:0 0 26px;padding:0;text-align:center}.rs-rel__g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.rs-rel a.rs-rel__c,.rs-rel a.rs-rel__c:visited{display:flex;flex-direction:column;justify-content:space-between;gap:22px;min-height:150px;padding:24px 24px 22px;border-radius:22px;background:linear-gradient(180deg,rgba(255,255,255,.065),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.13);color:#fff;text-decoration:none;font-size:18px;font-weight:700;line-height:1.45;transition:transform .25s,border-color .25s}.rs-rel a.rs-rel__c:hover{transform:translateY(-4px);border-color:rgba(202,252,1,.5);color:#fff}.rs-rel__m{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:600;color:#CAFC01}.rs-rel__m svg{width:15px;height:15px}.rs-rel--one .rs-rel__in{max-width:900px}.rs-rel--one .rs-rel__box{display:flex;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap;padding:28px 32px;border-radius:24px;background:linear-gradient(180deg,rgba(255,255,255,.065),rgba(255,255,255,.02));border:1px solid rgba(202,252,1,.35)}.rs-rel--one p{margin:0;font-size:19px;font-weight:700;color:#fff;line-height:1.4}.rs-rel--one p span{display:block;margin-top:6px;font-size:16px;font-weight:400;color:#c9cdbb}.rs-rel a.rs-rel__b,.rs-rel a.rs-rel__b:visited{display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 26px;border-radius:999px;background:linear-gradient(180deg,#e6ff5c,#CAFC01);color:#101400;font-size:16px;font-weight:700;text-decoration:none;box-shadow:0 4px 0 #7f9d00,0 14px 26px rgba(202,252,1,.2)}.rs-rel__b svg{width:16px;height:16px}body.single-projects{background:#101400}@media (max-width:767px){.rs-rel{padding:0 0 52px}.rs-rel__in{padding:0 16px}.rs-rel__g{grid-template-columns:1fr;gap:12px}.rs-rel a.rs-rel__c{min-height:0;font-size:17px;padding:20px}.rs-rel--one .rs-rel__box{padding:22px 20px}}</style>
RS_HTML_9X;
	echo "\n";
}, 99 );
add_action( 'elementor/theme/before_do_footer', function () {
	if ( rs_global_chrome_skip() ) {
		return;
	}
	if ( is_page( 25949 ) ) {
		echo <<<'RS_HTML_9X'
<div class="rs-rel" dir="rtl"><div class="rs-rel__in"><h2 class="rs-rel__h">כדאי לקרוא</h2><div class="rs-rel__g"><a class="rs-rel__c" href="https://ranshtam.com/woocommerce-vs-shopify/"><span>ווקומרס או שופיפיי, מה נכון לחנות שלכם ב-2026</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a><a class="rs-rel__c" href="https://ranshtam.com/%d7%90%d7%99%d7%9a-%d7%9c%d7%a9%d7%a4%d7%a8-%d7%94%d7%9e%d7%a8%d7%95%d7%aa-%d7%9c%d7%90%d7%aa%d7%a8%d7%99-%d7%90%d7%99%d7%a7%d7%95%d7%9e%d7%a8%d7%a1-%d7%9e%d7%93%d7%a8%d7%99%d7%9a-%d7%9e%d7%a2%d7%a9/"><span>איך לשפר המרות בחנות ווקומרס: מדריך מעשי לחנויות בישראל</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a><a class="rs-rel__c" href="https://ranshtam.com/%d7%94%d7%9e%d7%93%d7%a8%d7%99%d7%9a-%d7%94%d7%9e%d7%9c%d7%90-%d7%9c%d7%91%d7%a0%d7%99%d7%99%d7%aa-%d7%90%d7%aa%d7%a8%d7%99%d7%9d-%d7%9e%d7%a7%d7%a6%d7%95%d7%a2%d7%99%d7%99%d7%9d-%d7%9c%d7%a6%d7%9e/"><span>איך בונים אתר לעסק ב-2026, המדריך המעשי</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a></div></div></div>
RS_HTML_9X;
	}
	if ( is_page( 25384 ) ) {
		echo <<<'RS_HTML_9X'
<div class="rs-rel" dir="rtl"><div class="rs-rel__in"><h2 class="rs-rel__h">כדאי לקרוא</h2><div class="rs-rel__g"><a class="rs-rel__c" href="https://ranshtam.com/%d7%94%d7%9e%d7%93%d7%a8%d7%99%d7%9a-%d7%94%d7%9e%d7%9c%d7%90-%d7%9c%d7%aa%d7%97%d7%96%d7%95%d7%a7%d7%aa-%d7%90%d7%aa%d7%a8%d7%99-%d7%95%d7%95%d7%a8%d7%93%d7%a4%d7%a8%d7%a1-%d7%9c%d7%a9%d7%99%d7%a4/"><span>תחזוקת אתר וורדפרס: הצ&#x27;קליסט המלא לשבוע, לחודש ולרבעון</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a><a class="rs-rel__c" href="https://ranshtam.com/why-wordpress-sites-get-hacked/"><span>למה אתר וורדפרס נפרץ ב-2026: הזנחה, לא מזל רע</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a><a class="rs-rel__c" href="https://ranshtam.com/wordpress-plugin-updates/"><span>עדכון תוספים בוורדפרס: איך מעדכנים בלי לשבור את האתר</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a></div></div></div>
RS_HTML_9X;
	}
	if ( is_page( 25919 ) ) {
		echo <<<'RS_HTML_9X'
<div class="rs-rel" dir="rtl"><div class="rs-rel__in"><h2 class="rs-rel__h">כדאי לקרוא</h2><div class="rs-rel__g"><a class="rs-rel__c" href="https://ranshtam.com/%d7%94%d7%9e%d7%93%d7%a8%d7%99%d7%9a-%d7%94%d7%9e%d7%9c%d7%90-%d7%9c%d7%a4%d7%99%d7%aa%d7%95%d7%97-%d7%aa%d7%95%d7%a1%d7%a4%d7%99%d7%9d-%d7%9c%d7%95%d7%95%d7%a8%d7%93%d7%a4%d7%a8%d7%a1-%d7%9e%d7%90/"><span>איך לבנות תוסף וורדפרס, מדריך מעשי למפתחים ל-2026</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a><a class="rs-rel__c" href="https://ranshtam.com/wordpress-plugin-updates/"><span>עדכון תוספים בוורדפרס: איך מעדכנים בלי לשבור את האתר</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a><a class="rs-rel__c" href="https://ranshtam.com/%d7%9b%d7%99%d7%a6%d7%93-%d7%9c%d7%a9%d7%a4%d7%a8-%d7%90%d7%aa-%d7%9e%d7%94%d7%99%d7%a8%d7%95%d7%aa-%d7%90%d7%aa%d7%a8-%d7%95%d7%95%d7%a8%d7%93%d7%a4%d7%a8%d7%a1-%d7%95%d7%9c%d7%94%d7%92%d7%93%d7%99/"><span>איך לשפר את מהירות אתר וורדפרס ב-2026: 12 צעדים שעובדים</span><span class="rs-rel__m">לקריאת המאמר<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span></a></div></div></div>
RS_HTML_9X;
	}
	if ( is_singular( 'projects' ) && has_term( 'woocommerce', 'websitetype' ) ) {
		echo <<<'RS_HTML_9X'
<div class="rs-rel rs-rel--one" dir="rtl"><div class="rs-rel__in"><div class="rs-rel__box"><p>רוצים חנות כזאת?<span>כך אני בונה חנויות ווקומרס, מהאפיון ועד ההזמנה הראשונה.</span></p><a class="rs-rel__b" href="https://ranshtam.com/woocommerce-store/">לדף בניית החנויות<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H3m4-4L3 8l4 4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></a></div></div></div>
RS_HTML_9X;
	}
}, 3 );
add_action( 'elementor/page_templates/canvas/after_content', function () {
	if ( ! is_page( 21479 ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
<div class="rs-rel rs-rel--ty" dir="rtl" style="background:transparent;padding:0 0 60px;text-align:center"><a href="https://ranshtam.com/projects/" style="color:#c9cdbb;font-size:16px;text-decoration:underline;text-underline-offset:4px">בינתיים, אפשר להציץ בפרויקטים שבניתי</a></div>
RS_HTML_9X;
}, 20 );
add_action( 'wp_footer', function () {
	if ( is_admin() || ! is_singular( 'post' ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
<script nowprocket data-nowprocket="1" id="rs-toc-js">(function(){var c=document.querySelector('body.single-post .elementor-widget-theme-post-content');if(!c)return;if(c.querySelector('.rs-toc'))return;var hs=[].slice.call(c.querySelectorAll('h2')).filter(function(h){return !h.closest('.rs-toc,[class*="cta"],[class*="card"],aside');});if(hs.length<4)return;var d=document.createElement('details');d.className='rs-toc';if(window.matchMedia('(min-width:768px)').matches)d.open=true;var s=document.createElement('summary');s.textContent='במאמר הזה';d.appendChild(s);var ol=document.createElement('ol');hs.forEach(function(h,i){if(!h.id)h.id='s'+(i+1);var li=document.createElement('li'),a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent.trim();li.appendChild(a);ol.appendChild(li);});d.appendChild(ol);hs[0].parentNode.insertBefore(d,hs[0]);})();</script>
RS_HTML_9X;
	echo "\n";
}, 61 );
/* Accessibility: mark the main content region and fix Elementor loop list semantics. */
add_action( 'wp_footer', function () {
	if ( is_admin() || isset( $_GET['elementor-preview'] ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
<script nowprocket data-nowprocket="1" id="rs-a11y">(function(){var m=document.querySelector('[role=main]');if(!m){var c=['[data-elementor-type="wp-page"]','.elementor-location-single','.elementor-location-archive','.rs-rm'],i,e;for(i=0;i<c.length;i++){e=document.querySelector(c[i]);if(e){e.setAttribute('role','main');break;}}}[].forEach.call(document.querySelectorAll('.elementor-loop-container[role=list]'),function(l){[].forEach.call(l.children,function(k){if(!k.getAttribute('role'))k.setAttribute('role','listitem');});});})();</script>
RS_HTML_9X;
	echo "\n";
}, 62 );
add_action( 'elementor/theme/before_do_header', function () {
	if ( ! rs_global_chrome_skip() ) {
		ob_start();
	}
}, 999 );
add_action( 'elementor/theme/after_do_header', function () {
	if ( ! rs_global_chrome_skip() ) {
		ob_end_clean();
	}
}, 0 );
add_action( 'elementor/theme/before_do_footer', function () {
	if ( ! rs_global_chrome_skip() ) {
		ob_start();
	}
}, 999 );
add_action( 'elementor/theme/after_do_footer', function () {
	if ( ! rs_global_chrome_skip() ) {
		ob_end_clean();
	}
}, 0 );
add_action( 'elementor/theme/before_do_header', function () {
	if ( rs_global_chrome_skip() ) {
		return;
	}
	echo <<<'RS_HTML_9X'
@@HEADER@@
RS_HTML_9X;
}, 5 );
add_action( 'elementor/theme/before_do_footer', function () {
	if ( rs_global_chrome_skip() || ! is_page( 25949 ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
@@WOOEXTRA@@
RS_HTML_9X;
}, 4 );
add_action( 'elementor/theme/before_do_footer', function () {
	if ( rs_global_chrome_skip() || ! is_page( array( 25384, 25949, 25919 ) ) ) {
		return;
	}
	echo <<<'RS_HTML_9X'
@@CONTACT@@
RS_HTML_9X;
}, 5 );
add_action( 'elementor/theme/after_do_footer', function () {
	if ( rs_global_chrome_skip() ) {
		return;
	}
	echo <<<'RS_HTML_9X'
@@FOOTER@@
RS_HTML_9X;
}, 50 );
/* rs-stores-first: on the portfolio archive, WooCommerce stores come first, then everything else, newest first inside each group. */
add_action( 'pre_get_posts', function ( $q ) {
	if ( is_admin() || ! is_post_type_archive( 'projects' ) ) {
		return;
	}
	$pt = $q->get( 'post_type' );
	if ( 'projects' === $pt || ( is_array( $pt ) && in_array( 'projects', $pt, true ) ) ) {
		$q->set( 'rs_stores_first', 1 );
	}
} );
add_filter( 'posts_clauses', function ( $c, $q ) {
	if ( ! $q->get( 'rs_stores_first' ) ) {
		return $c;
	}
	$t = get_term_by( 'slug', 'woocommerce', 'websitetype' );
	if ( ! $t ) {
		return $c;
	}
	global $wpdb;
	$tt = (int) $t->term_taxonomy_id;
	$first = "(EXISTS(SELECT 1 FROM {$wpdb->term_relationships} rs_tr WHERE rs_tr.object_id = {$wpdb->posts}.ID AND rs_tr.term_taxonomy_id = {$tt})) DESC";
	$c['orderby'] = $first . ', ' . ( $c['orderby'] ? $c['orderby'] : "{$wpdb->posts}.post_date DESC" );
	return $c;
}, 10, 2 );
'''.replace('@@WOOEXTRA@@',open('../woo/extra.html',encoding='utf8').read().rstrip()).replace('@@SKIN2@@',open('../skin/skin2.css',encoding='utf8').read().rstrip()).replace('@@SKIN@@',open('../skin/skin.css',encoding='utf8').read().rstrip()).replace('@@CONTACT@@',open('g-contact.html',encoding='utf8').read().rstrip()).replace('@@HEADER@@',open('g-header.html',encoding='utf8').read().rstrip()).replace('@@FOOTER@@',open('g-footer.html',encoding='utf8').read().rstrip())
open('snippet.php','w',encoding='utf8').write(php); print('snippet',len(php))
