G = 'body:is(.single-post,.post-type-archive-projects,.category,.tag,.search,.page-id-24531,.page-id-24385,.page-id-24272,.page-id-21338)'
C = G + ' :is([data-elementor-type="wp-page"],.elementor-location-single,.elementor-location-archive)'
L = ['030a0bb', '0981f5a', 'c07af1d', '2a4baa8']
rules = [
    '@font-face{font-family:"Nostela FS";font-weight:500;font-style:normal;font-display:swap;src:url(https://ranshtam.com/wp-content/uploads/fonts/Nostela_Fs-Medium.woff2) format("woff2")}',
    C + ' :is(h1,h2){font-family:"Nostela FS",Talent,sans-serif!important;font-weight:500!important;letter-spacing:0!important}',
    C + ' h1{font-size:clamp(28px,3.200vw,46px)!important;line-height:1.14!important}',
    'body.single-post .elementor-location-single h1{font-size:clamp(24px,2.300vw,34px)!important;line-height:1.22!important}',
    C + ' h2{font-size:clamp(21px,1.900vw,28px)!important;line-height:1.24!important}',
    '@media (max-width:767px){' + C + ' h1{font-size:clamp(23px,6.6vw,27px)!important;line-height:1.18!important}' + 'body.single-post .elementor-location-single h1{font-size:clamp(18px,5vw,20px)!important;line-height:1.3!important}' + C + ' h2{font-size:clamp(17px,4.7vw,19px)!important;line-height:1.3!important}' + C + ' :is(h1,h2){text-wrap:balance}}',
    '/* rs-skin: RS Dark Lime over blog, posts, projects and legal pages */',
    G + '{background:#101400!important}',
    C + '{color:#c9cdbb}',
    C + ' :is(h1,h2,h3,h4,h5,h6,.elementor-heading-title:not(span)){color:#fff!important}',
    C + ' :is(p,li,td,dd,dt,figcaption,.elementor-widget-text-editor){color:#c9cdbb!important}',
    C + ' :is(strong,b,th){color:#fff!important}',
    C + ' p.elementor-heading-title{color:#c9cdbb!important}',
    C + ' .elementor-widget-theme-post-content a:not([class*="button"]):not([class*="btn"]):not([class*="cta"]),' + C + ' .elementor-widget-text-editor a:not([class*="button"]):not([class*="btn"]):not([class*="cta"]){color:#CAFC01!important;text-decoration-color:rgba(202,252,1,.45)!important}',
    C + ' :is(th,thead td){background:rgba(255,255,255,.07)!important;border-color:rgba(255,255,255,.14)!important}',
    C + ' td{background:transparent!important;border-color:rgba(255,255,255,.12)!important}',
    C + ' tr:nth-child(even) td{background:rgba(255,255,255,.03)!important}',
    C + ' table{border-color:rgba(255,255,255,.14)!important}',
    C + ' :is(code,pre,kbd){background:rgba(255,255,255,.08)!important;color:#eaff7a!important;border-color:rgba(255,255,255,.14)!important}',
    C + ' :is(.rs-note,blockquote){background:linear-gradient(180deg,rgba(202,252,1,.09),rgba(202,252,1,.03))!important;border-color:rgba(202,252,1,.4)!important;color:#dfe3d2!important}',
    C + ' :is(.rs-note,blockquote) :is(p,li,span){color:#dfe3d2!important}',
    C + ' [class*="copy-box"]{color:#fff!important;border-color:rgba(255,255,255,.16)!important}',
    C + ' hr{border-color:rgba(255,255,255,.14)!important;background:rgba(255,255,255,.14)!important}',
    C + ' .elementor-widget-divider .elementor-divider-separator{border-color:rgba(255,255,255,.14)!important}',
    ','.join(C + ' .elementor-element-' + i for i in L) + '{background:rgba(255,255,255,.05)!important;border-color:rgba(255,255,255,.14)!important}',
    C + ' .elementor-element-32f5c7f3{border-color:rgba(255,255,255,.16)!important}',
    C + ' .elementor-widget-theme-post-content [style*="background"]:not(a){background:rgba(255,255,255,.06)!important}',
    C + ' .elementor-widget-theme-post-content [style*="color"]:not(a){color:inherit!important}',
    C + ' .elementor-widget-button a.elementor-button[class]:not(.rs-x){transition:background .2s,border-color .2s,color .2s}',
    C + ' a.elementor-button[href*="/category/"]{background:rgba(255,255,255,.05)!important;border-color:rgba(255,255,255,.26)!important}',
    C + ' a.elementor-button[href*="/category/"] span{color:#fff!important}',
]
PC = 'body.single-post .elementor-widget-theme-post-content'
TX = ':is(' + PC + ' .rs-guide,' + PC + ' > .elementor-widget-container,' + PC + ')'
rules += [
    # ---- long-form readability: bigger type, looser leading, a measure of about 70 characters
    PC + ' :is(p,li,td,th,dd,blockquote){font-size:18px!important;line-height:1.8!important}',
    PC + ' :is(p,li,dd):not(.rs-toc *){color:#dfe3d2!important}',
    TX + ' > :is(p,ul,ol,h2,h3,h4,blockquote,dl){max-width:66ch}',
    TX + ' > p{margin-bottom:1.15em!important}',
    PC + ' li{margin-bottom:.5em}',
    PC + ' :is(td,th){font-size:16px!important;line-height:1.6!important}',
    PC + ' h2{scroll-margin-top:100px}',
    '@media (max-width:767px){' + PC + ' :is(p,li,dd,blockquote){font-size:17px!important;line-height:1.75!important}' + PC + ' :is(td,th){font-size:13px!important;line-height:1.5!important}' + PC + ' table{display:block;max-width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch}}',
    # ---- table of contents (built by script from the h2 headings)
    '.rs-toc{max-width:66ch;margin:8px 0 34px;border-radius:18px;background:linear-gradient(180deg,rgba(255,255,255,.065),rgba(255,255,255,.02));border:1px solid rgba(255,255,255,.13)}',
    '.rs-toc summary{list-style:none;cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 20px;font-family:Talent,Arial,sans-serif;font-size:16px;font-weight:700;color:#fff}',
    '.rs-toc summary::-webkit-details-marker{display:none}',
    '.rs-toc summary::after{content:"+";flex:none;width:28px;height:28px;border-radius:50%;border:1px solid rgba(255,255,255,.25);display:grid;place-items:center;font-size:18px;font-weight:400;line-height:1}',
    '.rs-toc[open] summary::after{content:"\\2212";background:#CAFC01;border-color:#CAFC01;color:#101400}',
    PC + ' .rs-toc ol{list-style:none;margin:0!important;padding:0 20px 18px!important;counter-reset:t;display:flex;flex-direction:column;gap:2px;max-width:none}',
    PC + ' .rs-toc li{counter-increment:t;margin:0!important;font-size:16px!important;line-height:1.5!important}',
    'body.single-post.single-post .elementor-widget-theme-post-content .rs-toc a,body.single-post.single-post .elementor-widget-theme-post-content .rs-toc a:visited{display:flex;gap:12px;padding:8px 0;color:#dfe3d2!important;text-decoration:none!important;border:0!important;background:none!important;font-weight:500}',
    PC + ' .rs-toc a::before{content:counter(t,decimal-leading-zero);flex:none;color:#CAFC01;font-size:13px;font-weight:700;letter-spacing:.04em;padding-top:3px;direction:ltr}',
    'body.single-post.single-post .elementor-widget-theme-post-content .rs-toc a:hover{color:#CAFC01!important}',
]
rules += ['body.page-id-24531 [data-elementor-type="wp-page"] p a:not([class*="button"]){text-decoration:underline!important;text-underline-offset:3px}']
rules += [
    PC + ' .rs-hire{max-width:66ch;margin:10px 0 34px;padding:22px 24px;border-radius:18px;background:radial-gradient(80% 140% at 100% 0,rgba(202,252,1,.14),rgba(202,252,1,0) 60%),linear-gradient(180deg,rgba(255,255,255,.065),rgba(255,255,255,.02));border:1px solid rgba(202,252,1,.4)}',
    PC + ' .rs-hire p.rs-hire__t{margin:0!important;font-size:19px!important;line-height:1.4!important;font-weight:700;color:#fff!important}',
    PC + ' .rs-hire p.rs-hire__p{margin:6px 0 16px!important;font-size:16px!important;line-height:1.6!important}',
    'body.single-post.single-post .elementor-widget-theme-post-content .rs-hire a.rs-hire__b,body.single-post.single-post .elementor-widget-theme-post-content .rs-hire a.rs-hire__b:visited{display:inline-flex;align-items:center;height:46px;padding:0 24px;border-radius:999px;background:linear-gradient(180deg,#e6ff5c,#CAFC01)!important;color:#101400!important;font-size:15.5px;font-weight:700;text-decoration:none!important;border:0!important;box-shadow:0 4px 0 #7f9d00}',
]
css = '\n'.join(rules) + '\n'
open('skin2.css', 'w', encoding='utf8').write(css)
print('skin2 bytes', len(css))
