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
h=rep(h,'<a class="rs-hd__skip" href="#services">','<a class="rs-hd__skip" href="#content">')
h=rep(h,'href="#check" data-s="check"','href="%s#contact" data-s="form"'%ROOT,2)
h=absol(h)
h=rep(h,'</style>','''  .rs-hd--g .rs-hd__bar{background:rgba(16,20,0,.93)}
    .rs-hd-sp{height:92px;background:#101400}
    #form,#reviews,#packages,#content{scroll-margin-top:96px}
    .elementor-location-header{display:none!important}
    @media (max-width:980px){.rs-hd-sp{height:76px}}
  </style>''')
h=rep(h,"lastY=window.pageYOffset, raf=0, lock=0, act='';","lastY=window.pageYOffset, raf=0, lock=0, act='', gAct=location.pathname.indexOf('/projects')===0?'projects':'';")
h=rep(h,"      setAct(cur);\n    }","      if(!cur)cur=gAct;\n      setAct(cur);\n    }")
h=h.rstrip()+'\n<div class="rs-hd-sp" aria-hidden="true"></div>\n'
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
'''.replace('@@WOOEXTRA@@',open('../woo/extra.html',encoding='utf8').read().rstrip()).replace('@@SKIN2@@',open('../skin/skin2.css',encoding='utf8').read().rstrip()).replace('@@SKIN@@',open('../skin/skin.css',encoding='utf8').read().rstrip()).replace('@@CONTACT@@',open('g-contact.html',encoding='utf8').read().rstrip()).replace('@@HEADER@@',open('g-header.html',encoding='utf8').read().rstrip()).replace('@@FOOTER@@',open('g-footer.html',encoding='utf8').read().rstrip())
open('snippet.php','w',encoding='utf8').write(php); print('snippet',len(php))
