"""Builds the pages. Run: python3 tools/data.py && python3 tools/build.py. Raise V after css or js changes."""
import os,html,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import PR,REST,K,W
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
V=3; SITE='https://creabeedemo.vercel.app/'
LG=open('tools/logo.svg').read().replace(' xmlns="http://www.w3.org/2000/svg"','')
e=lambda s:html.escape(s,quote=True)
def T(tag,en,ar,cls='',x=''): return f'<{tag}{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{" "+x if x else ""} data-en="{e(en)}" data-ar="{e(ar)}">{html.escape(en)}</{tag}>'
S=lambda en,ar:T('span',en,ar)
O=lambda o,tag='span',cls='':T(tag,o['en'],o['ar'],cls)
ARR='<svg class="aw" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
I=lambda d:f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{d}" fill="none" stroke="currentColor" stroke-width="1.800" stroke-linejoin="round" stroke-linecap="round"/></svg>'
WA=I('M4 20l1.300-4A8.200 8.200 0 1 1 8.300 19zM9 8.800c0 3.400 2.800 6.200 6.200 6.200l.8-1.700-2.100-1-.8.8a5.500 5.500 0 0 1-2.200-2.200l.8-.8-1-2.100z')
IC=dict(work=I('M4 20V9l8-5 8 5v11zM9.500 20v-6h5v6'),prop=I('M12 21s7-6.200 7-11.500A7 7 0 0 0 5 9.500C5 14.800 12 21 12 21zM12 12a2.500 2.500 0 1 0 0-5 2.500 2.500 0 0 0 0 5z'),serv=I('M4 7h16M4 12h16M4 17h10'),start=I('M12 5v14M5 12h14'))
def im(R,src,alt,cls='',eager=False,w=0,h=0):
    u=src if src.startswith('http') else R+src
    d=f' width="{w}" height="{h}"' if w else ''
    return f'<span class="ph {cls}"><img src="{e(u)}" alt="{e(alt)}"{d} {"fetchpriority=high" if eager else "loading=lazy"} decoding="async" referrerpolicy="no-referrer" onerror="this.parentNode.classList.add(&quot;nx&quot;)"></span>'
def th(p):
    u,w,h=p
    return u.replace('.webp',f'-768x{h}.webp') if u.startswith('http') and w==768 else u
BTN=lambda href,en,ar,cls='',x='':f'<a class="btn {cls}" href="{href}" {x}>{S(en,ar)}{ARR}</a>'
def page(path,title,desc,body,cur='',cls=''):
    d=path.count('/'); R='../'*d
    if path=='404.html': R='/'
    N=(('projects/','Projects','المشاريع','work'),('properties/','Properties','العقارات','prop'),('services/','Services','الخدمات','serv'))
    nav=''.join(f'<a href="{R}{h}"{" aria-current=page" if cur==h else ""}>{S(a,b)}</a>' for h,a,b,_ in N)
    bot=''.join(f'<a href="{R}{h}"{" aria-current=page" if cur==h else ""}>{IC[i]}{S(a,b)}</a>' for h,a,b,i in N)
    h=f'''<!DOCTYPE html>
<html lang="en" dir="ltr" data-r="{R}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="noindex">
<meta name="theme-color" content="#fcee4c">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:image" content="{SITE}img/og.jpg?v={V}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{R}img/icon.png">
<link rel="preconnect" href="https://creabee.com">
<link rel="preload" as="font" type="font/woff2" href="{R}fonts/archivo.woff2" crossorigin>
<link rel="stylesheet" href="{R}css/site.css?v={V}">
<script>(function(h){{h.classList.add('js');try{{if(localStorage.getItem('cb-lang')==='ar'){{h.lang='ar';h.dir='rtl'}}}}catch(e){{}}}})(document.documentElement);window.va=window.va||function(){{(window.vaq=window.vaq||[]).push(arguments)}}</script>
</head>
<body class="{cls}">
<a class="skip" href="#main">{S('Skip to the page','الانتقال إلى الصفحة')}</a>
<header class="side">
<a class="logo" href="{R or './'}" aria-label="CreaBee">{LG}</a>
<nav>{nav}</nav>
<div class="sb"><p class="op" data-open></p><a data-call href="tel:+9613844008" dir="ltr">03 844 008</a><a data-wa target="_blank" rel="noopener" href="#">WhatsApp</a>{BTN(R+'start/','Start a project','ابدأ مشروعك','bk')}</div>
<button type="button" class="lang" id="lang" aria-label="العربية">عربي</button>
</header>
<main id="main">{body}
<footer class="foot"><div class="fw">
{T('p','Tell us what you want to build.','أخبرنا ماذا تريد أن تبني.','fb')}
<div class="cta">{BTN(R+'start/','Start a project','ابدأ مشروعك','bk')}<a class="btn ol" data-wa target="_blank" rel="noopener" href="#">{S('WhatsApp us','راسلنا على واتساب')}</a></div>
<dl><div><dt>{S('Office','المكتب')}</dt><dd><a data-map target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query=CreaBee+Ashkout+Keserwan">{S('Amin Sfeir Building, 3rd floor, Shmis St., Ashkout, Keserwan','بناية أمين صفير، الطابق الثالث، شارع شميس، عشقوت، كسروان')}</a></dd></div>
<div><dt>{S('Hours','الدوام')}</dt><dd>{S('Monday to Friday, 8 AM to 5 PM. Saturday, 8 AM to 1 PM.','الاثنين إلى الجمعة، 8 صباحًا إلى 5 مساءً. السبت، 8 صباحًا إلى 1 ظهرًا.')}</dd></div>
<div><dt>{S('Contact','التواصل')}</dt><dd><a data-call href="tel:+9613844008" dir="ltr">+961 3 844 008</a><br><a data-mail href="mailto:info@creabee.com">info@creabee.com</a><br><a href="https://www.instagram.com/creabee.sarl/" target="_blank" rel="noopener">Instagram</a></dd></div></dl>
<p class="made">{S('Demo made by Yalla Website. This isn’t CreaBee’s official site, which is creabee.com.','نموذج من تصميم Yalla Website. هذا ليس الموقع الرسمي لـ CreaBee، وهو creabee.com.')}</p>
</div></footer></main>
<nav class="bot" aria-label="Main">{bot}<a data-wa target="_blank" rel="noopener" href="#">{WA}<span>WhatsApp</span></a><a class="go" href="{R}start/"{" aria-current=page" if cur=='start/' else ""}>{IC['start']}{S('Start','ابدأ')}</a></nav>
<div class="lb" id="lb" hidden role="dialog" aria-modal="true"><button type="button" data-x aria-label="Close">{I('M5 5l14 14M19 5L5 19')}</button><button type="button" data-p aria-label="Previous">{I('M15 5l-7 7 7 7')}</button><img alt="" referrerpolicy="no-referrer"><button type="button" data-n aria-label="Next">{I('M9 5l7 7-7 7')}</button></div>
<script src="{R}js/data.js?v={V}"></script>
<script src="{R}js/app.js?v={V}"></script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''
    os.makedirs(os.path.dirname(path) or '.',exist_ok=True); open(path,'w').write(h)
by={p['id']:p for p in PR}
def card(R,i,cls=''):
    p=by[i]; return f'<a class="pc rv {cls}" href="{R}projects/{i}/">{im(R,p["c"],p["n"]["en"])}<span class="pt">{O(p["n"],"b")}<span>{O(p["p"])}</span></span></a>'
WHAT=(('build','Build a home','ابنِ بيتك','We draw it, handle the permits and build it.','نرسم، نتابع الرخص، ونبني.'),('renovate','Renovate or restore','جدّد أو رمّم','Apartments, old stone houses, shops and churches.','شقق، بيوت حجر قديمة، محلات وكنائس.'),('land','I own land','عندي أرض','Find out what it’s worth and what you can build on it.','اعرف قيمتها وماذا يمكنك أن تبني عليها.'),('property','Buy, sell or rent','اشترِ، بِع أو أجّر','Homes, land and commercial space across Lebanon.','بيوت وأراضٍ ومساحات تجارية في كل لبنان.'))
A='2026/09/joseph-bassil-apartment-before-01.jpg'
def ba(name,place,a,b): return f'<figure class="ba rv" data-ba="1"><div class="bf">{im("",a,"","a")}{im("",b,"","b")}</div><figcaption><span>{O(name,"b")}{O(place)}</span><span class="sw" role="group"><button type="button" data-s="0">{S("Before","قبل")}</button><button type="button" data-s="1" class="on">{S("After","بعد")}</button></span></figcaption></figure>'
home=f'''
<section class="hero"><div class="ht">{T('h1','One team designs it, builds it and looks after it.','فريق واحد يصمّم ويبني ويهتم بما بعد التسليم.')}
<p>{S('Architecture, construction and real estate from Ashkout. 68 projects since 2003, in Lebanon and Saudi Arabia.','هندسة معمارية وبناء وعقارات من عشقوت. 68 مشروعًا منذ 2003، في لبنان والسعودية.')}</p>
<div class="cta">{BTN('start/','Start a project','ابدأ مشروعك','bk')}<a class="btn ol" href="projects/">{S('See the work','شاهد أعمالنا')}</a></div></div>
<a class="hp" href="projects/saint-maron-convent/"><picture><source media="(max-width:700px)" srcset="img/maron-s.webp"><img src="img/maron.webp" alt="Saint Maron Convent in Beit Shabab, restored by CreaBee" width="1800" height="1567" fetchpriority="high"></picture><span>{S('Saint Maron Convent, Beit Shabab. Restored by us.','دير مار مارون، بيت شباب. من ترميمنا.')}</span></a></section>

<section class="what"><div class="in">{T('h2','What do you need?','ماذا تحتاج؟','rv')}<div class="wl">{''.join(f'<a class="rv" href="start/?for={k}"><b>{S(a,b)}</b>{S(c,d)}{ARR}</a>' for k,a,b,c,d in WHAT)}</div></div></section>

<section class="sel"><div class="in"><div class="hr rv">{T('h2','Recent work','من أعمالنا')}<a class="tl" href="projects/">{S('All projects','كل المشاريع')}</a></div>
<div class="mos">{card('','khoury-house','m1')}{card('','rizk-villa','m2')}{card('','la-rampe','m3')}{card('','joseph-bassil-apartment','m4')}</div></div></section>

<section class="bas"><div class="in">{T('h2','Before we started, and after','قبل أن نبدأ، وبعد','rv')}<div class="bg">{ba(by['joseph-bassil-apartment']['n'],by['joseph-bassil-apartment']['p'],W+A,W+'2026/10/joseph-bassil-apartment-03-living-and-dining.webp')}{ba(by['khoury-house']['n'],by['khoury-house']['p'],W+'2026/10/khoury-traditional-house-28-front-facade-during-works.webp',W+'2026/10/khoury-traditional-house-03-restored-front-facade.webp')}</div></div></section>

<section class="pro"><div class="in"><div class="hr rv">{T('h2','For sale now','معروض للبيع الآن')}<a class="tl" href="properties/">{S('All properties','كل العقارات')}</a></div><div class="pg" data-props="2"></div></div></section>

<section class="abr"><div class="in">{im('','img/site.webp','CreaBee building site','rv')}<div class="rv">{T('h2','Living abroad? Build here anyway.','تعيش في الخارج؟ ابنِ هنا.')}<p>{S('You get one person to talk to and progress reports with photos on a set schedule. Decisions are written down. On some projects you can also watch the site by camera.','لديك شخص واحد تتواصل معه، وتقارير مع صور في مواعيد محددة. القرارات مكتوبة. وفي بعض المشاريع يمكنك متابعة الورشة بالكاميرا.')}</p><a class="btn ye" data-wa="abroad" target="_blank" rel="noopener" href="#">{S('Ask on WhatsApp','اسأل على واتساب')}{ARR}</a></div></div></section>
'''
page('index.html','CreaBee | Architecture, construction and real estate in Ashkout, Lebanon','One team designs, builds and manages homes, restorations and commercial projects in Lebanon. 68 projects since 2003. Office in Ashkout, Keserwan.',home,cls='home')

fl=''.join(f'<button type="button" data-k="{k}">{O(v)}</button>' for k,v in K.items())
allp=[dict(p,link=p['id']) for p in PR]+REST
rows=''.join((f'<a href="{p["link"]}/" ' if p.get('link') else '<div ')+f'class="lr" data-k="{p["k"]}">{O(p["n"],"b")}{O(p["p"])}{O(K[p["k"]],"span","kd")}{ARR if p.get("link") else ""}'+('</a>' if p.get('link') else '</div>') for p in allp)
grid=''.join(card('../',p['id']).replace('class="pc','data-k="'+p['k']+'" class="pc') for p in PR)
page('projects/index.html','Projects | CreaBee, Lebanon','Villas, apartment buildings, interiors, restorations, churches and commercial projects by CreaBee in Lebanon and Saudi Arabia.',f'''
<section class="top"><div class="in">{T('h1','Projects','المشاريع')}<div class="fl" id="fl"><button type="button" data-k="" class="on">{S('All','الكل')}</button>{fl}</div></div></section>
<section><div class="in"><div class="gr" id="gr">{grid}</div><div class="ls" id="ls">{T('h2','The full list','القائمة الكاملة')}{rows}</div></div></section>''','projects/')
for i,p in enumerate(PR):
    n=PR[(i+1)%len(PR)]; R='../../'
    gal=''.join(f'<button type="button" class="gi rv {"po" if h>w else ""}" data-full="{e(u if u.startswith("http") else R+u)}">{im(R,th([u,w,h]),p["n"]["en"],"",False,w,h)}</button>' for u,w,h in p['ph'][1:])
    page(f'projects/{p["id"]}/index.html',f'{p["n"]["en"]}, {p["p"]["en"]} | CreaBee',p['t']['en'],f'''
<section class="ptop"><div class="in">{O(p['n'],'h1')}{O(p['t'],'p')}<dl><div><dt>{S('Location','الموقع')}</dt><dd>{O(p['p'])}</dd></div><div><dt>{S('What we did','ما قمنا به')}</dt><dd>{O(p['s'])}</dd></div><div><dt>{S('Status','الحالة')}</dt><dd>{O(p['st'])}</dd></div></dl></div>
<button type="button" class="ph0" data-full="{e(p['ph'][0][0] if p['ph'][0][0].startswith('http') else R+p['ph'][0][0])}">{im(R,p['ph'][0][0],p['n']['en'],'',True)}</button></section>
<section><div class="in"><div class="gal" id="gal">{gal}</div>
<div class="ask rv">{T('h2','Want something like this?','تريد شيئًا مشابهًا؟')}<div class="cta">{BTN(R+'start/','Start a project','ابدأ مشروعك','ye')}<a class="btn ol" data-wa="{e(p['n']['en'])}|{e(p['n']['ar'])}" target="_blank" rel="noopener" href="#">{S('Ask about this project','اسأل عن هذا المشروع')}</a></div></div></div></section>
<a class="nx1" href="../{n['id']}/"><div class="in">{S('Next','التالي')}{O(n['n'],'b')}{ARR}</div></a>''','projects/','pp')

page('properties/index.html','Properties for sale and rent in Lebanon | CreaBee','Land, warehouses, homes and commercial space for sale and rent across Lebanon, from CreaBee and its brokerage Assanad.',f'''
<section class="top"><div class="in">{T('h1','Properties','العقارات')}<p>{S('Listed by Assanad, our own brokerage.','معروضة عبر السند، ذراعنا للوساطة العقارية.')}</p><div class="fl" id="pf"></div></div></section>
<section><div class="in"><div class="pg" data-props="99"></div>
<div class="two"><form class="bx rv" data-form="want" novalidate>{T('h2','Looking for something else?','تبحث عن شيء آخر؟')}<p>{S('Tell us once. We message you when it comes up.','أخبرنا مرة واحدة، ونراسلك عندما يتوفر.')}</p><label>{S('What are you looking for?','ماذا تبحث عنه؟')}<input name="what" required></label><label>{S('Area','المنطقة')}<input name="area"></label><label>{S('Budget in USD','الميزانية بالدولار')}<input name="budget" inputmode="numeric"></label><label>{S('Name','الاسم')}<input name="name" autocomplete="name" required></label><p class="err" role="alert"></p><button class="btn bk">{S('Send on WhatsApp','أرسل على واتساب')}{ARR}</button></form>
<form class="bx yl rv" data-form="sell" novalidate>{T('h2','Selling or renting out?','تبيع أو تؤجّر؟')}<p>{S('Send the basics and we tell you what it’s worth.','أرسل المعلومات الأساسية ونخبرك بقيمته.')}</p><label>{S('What is it?','ما هو العقار؟')}<input name="what" required></label><label>{S('Where is it?','أين يقع؟')}<input name="area" required></label><label>{S('Size in m²','المساحة بالمتر المربع')}<input name="size" inputmode="numeric"></label><label>{S('Name','الاسم')}<input name="name" autocomplete="name" required></label><p class="err" role="alert"></p><button class="btn bk">{S('Send on WhatsApp','أرسل على واتساب')}{ARR}</button></form></div></div></section>''','properties/')

SV=(('Consultancy','الاستشارات','Know before you spend. We check the land, what the law lets you build, what it will cost and what it will be worth.','اعرف قبل أن تدفع. ندرس الأرض، وما يسمح به القانون، والكلفة، والقيمة المتوقعة.',('Land evaluation','تقييم الأراضي'),('Feasibility studies','دراسات الجدوى'),('Permits','الرخص'),('Property valuation','تخمين العقارات'),'shmis-building','land'),
('Architecture','الهندسة المعمارية','Homes, buildings, clinics, shops and churches, drawn by the same team that will build them.','بيوت وبنايات ومراكز صحية ومحلات وكنائس، يرسمها الفريق نفسه الذي سيبنيها.',('Architectural design','تصميم معماري'),('Interior design','تصميم داخلي'),('Design review','مراجعة التصاميم'),None,'la-rampe','build'),
('Construction','البناء','From the first concrete to the last stone. We also restore old houses and convents with their stone and arches kept.','من أول صبّة إلى آخر حجر. ونرمّم أيضًا البيوت والأديرة القديمة مع الحفاظ على حجرها وقناطرها.',('New buildings','بناء جديد'),('Stonework','أعمال الحجر'),('Interior works','أعمال داخلية'),('Restoration','ترميم'),'khoury-house','build'),
('Real estate','العقارات','Assanad, our brokerage, takes a sale or a rental from the valuation to the signature.','السند، ذراعنا للوساطة، يتابع البيع أو الإيجار من التخمين إلى التوقيع.',('Apartments and villas','شقق وفيلات'),('Land','أراضٍ'),('Commercial space','مساحات تجارية'),None,'rizk-villa','property'),
('Property management','إدارة العقارات','We stay after the keys are handed over: maintenance, repairs and improvements.','نبقى معك بعد تسليم المفاتيح: صيانة وتصليحات وتحسينات.',None,None,None,None,'joseph-bassil-apartment','property'))
sv=''.join(f'<article class="sv rv"><div>{T("h2",a,b)}<p>{S(c,d)}</p>'+('<ul>'+''.join(f'<li>{S(*x)}</li>' for x in (q1,q2,q3,q4) if x)+'</ul>' if q1 else '')+f'<a class="tl" href="../start/?for={f}">{S("Ask about this","اسأل عن هذه الخدمة")}</a></div>{im("../",by[pi]["c"],by[pi]["n"]["en"])}</article>' for a,b,c,d,q1,q2,q3,q4,pi,f in SV)
page('services/index.html','Services: consultancy, architecture, construction, real estate | CreaBee','What CreaBee does: land and feasibility studies, permits, architecture, construction, restoration, brokerage and property management in Lebanon.',f'''
<section class="top"><div class="in">{T('h1','Services','الخدمات')}<p>{S('Take one of them, or all five from the same team. Fees are agreed before the work starts.','خذ واحدة منها، أو الخمس من الفريق نفسه. ونتفق على الأتعاب قبل بدء العمل.')}</p></div></section>
<section><div class="in svs">{sv}</div></section>''','services/')

ch=''.join(f'<label><input type="radio" name="for" value="{k}"><span>{S(a,b)}</span></label>' for k,a,b,_,_ in WHAT)
page('start/index.html','Start a project | CreaBee, Ashkout','Tell CreaBee what you want to build, renovate, buy or sell, and send it on WhatsApp.',f'''
<section class="stp"><div class="in"><div>{T('h1','Start a project','ابدأ مشروعك')}<p>{S('Five quick answers. It opens WhatsApp with everything written, and we take it from there.','خمس إجابات سريعة. يفتح واتساب وكل شيء مكتوب، ونكمل معك من هناك.')}</p><p>{S('The first conversation is about your idea. Fees are agreed before any work starts.','الحديث الأول هو عن فكرتك. ونتفق على الأتعاب قبل أي عمل.')}</p></div>
<form class="bx" data-form="start" novalidate><fieldset><legend>{S('What do you need?','ماذا تحتاج؟')}</legend><div class="ch">{ch}</div></fieldset>
<label>{S('Where is it?','أين الموقع؟')}<input name="area" required data-ph-en="Village or city" data-ph-ar="البلدة أو المدينة"></label><label>{S('Size in m², if you know it','المساحة بالمتر المربع، إذا كنت تعرفها')}<input name="size" inputmode="numeric"></label><label>{S('Tell us about it','أخبرنا عنه')}<textarea name="note" rows="3"></textarea></label><label>{S('Your name','اسمك')}<input name="name" autocomplete="name" required></label>
<p class="err" role="alert"></p><button class="btn bk">{S('Send on WhatsApp','أرسل على واتساب')}{ARR}</button></form></div></section>''','start/','spg')
page('404.html','Page not found | CreaBee','This page does not exist.',f'<section class="top"><div class="in">{T("h1","There’s nothing built here.","لا شيء مبني هنا.")}{BTN("/","Back to the start","العودة إلى البداية","ye")}</div></section>')
print('ok')
