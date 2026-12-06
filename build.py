from pathlib import Path
from html import escape
from urllib.parse import quote
from shutil import copy2
dist=Path('.')
nav=[('home','Home','index.html'),('services','Services','services.html'),('about','About','about.html'),('contact','Contact','contact.html')]
logo='<img src="assets/jmclogo.png" width="768" height="244" alt="JMC BPO Services">'
def icon(name):
    paths={'headset':'<path d="M3 14v-2a9 9 0 0 1 18 0v2m-18 0a2 2 0 0 1 2-2h1v7H5a2 2 0 0 1-2-2zm18 0a2 2 0 0 0-2-2h-1v7h1a2 2 0 0 0 2-2zm-3 5c0 2-2 2-5 2"/>','ops':'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>','chart':'<path d="M3 3v18h18M7 16l5-5 3 3 5-7"/>','check':'<path d="m5 12 4 4L19 6"/>','server':'<rect x="3" y="3" width="18" height="7" rx="2"/><rect x="3" y="14" width="18" height="7" rx="2"/><path d="M7 6.5h.01M7 17.5h.01"/>','pin':'<path d="M20 10c0 6-8 11-8 11s-8-5-8-11a8 8 0 1 1 16 0Z"/><circle cx="12" cy="10" r="2.5"/>','mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>','phone':'<path d="M8 3H5a2 2 0 0 0-2 2c0 9 7 16 16 16a2 2 0 0 0 2-2v-3l-5-2-2 2a10 10 0 0 1-6-6l2-2Z"/>'}
    return '<svg aria-hidden="true" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">'+paths[name]+'</svg>'
def links(active,footer=False):
    return ''.join(f'<a href="{url}"'+(' aria-current="page"' if slug==active else '')+f'>{label}</a>' for slug,label,url in nav)
def button(label,url,secondary=False):
    return f'<a class="btn'+(' secondary' if secondary else '')+f'" href="{url}">{label}</a>'
def page(slug,title,description,body):
    name=dict((key,url) for key,_,url in nav)[slug]
    (dist/name).write_text(f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>{escape(title)} | JMC BPO Services</title><meta name="description" content="{escape(description,quote=True)}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><link rel="stylesheet" href="glass.css">
<script src="site.js" defer></script></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap header-inner">
<a class="brand" href="index.html">{logo}</a>
<button hidden type="button" class="menu" aria-expanded="false" aria-controls="primary-nav"><span class="menu-icon" aria-hidden="true"></span> Menu</button>
<nav id="primary-nav" aria-label="Main navigation">{links(slug)}</nav>
<a class="btn header-cta" href="mailto:management@jmcbpo.com">Email JMC</a>
</div></header>
<main id="main" tabindex="-1">{body}</main>
<footer class="site-footer"><div class="wrap">
<div class="footer-grid"><div><a class="brand" href="index.html">{logo}</a><p>JMC BPO Services Private Limited<br>Business and knowledge process outsourcing.</p></div>
<nav aria-label="Footer navigation"><strong>Explore</strong>{links(slug,True)}</nav>
<div class="footer-contact"><strong>Get in touch</strong><a href="mailto:management@jmcbpo.com">management@jmcbpo.com</a><a href="tel:+911147528612">011 47528612</a><p>Tughlaqabad Extension, New Delhi</p></div></div>
<div class="footer-bottom"><span>© JMC BPO Services Private Limited</span><a href="#main">Back to top</a></div>
</div></footer></body></html>''',encoding='utf8')
def img(fname,alt='',cls='',eager=False):
    return f'<img class="{cls}" src="assets/{quote(fname)}" alt="{escape(alt,quote=True)}" '+('fetchpriority="high"' if eager else 'loading="lazy" decoding="async"')+'>'
def photo(filename,alt,width,height,hero=False):
    sizes='(max-width: 760px) calc(100vw - 32px), (max-width: 1264px) 46vw, 570px'
    candidate=', '.join(f'assets/{filename}-{w}.webp {w}w' for w in (640,1024,width))
    loading='fetchpriority="high"' if hero else 'loading="lazy" decoding="async"'
    return f'<img src="assets/{filename}-1024.webp" srcset="{candidate}" sizes="{sizes}" width="{width}" height="{height}" alt="{escape(alt,quote=True)}" {loading}>'
def cta(heading='Let’s talk about your outsourcing needs.',copy='Tell us what you need support with, whether it’s customer service, operations, collections or IT.'):
    return f'''<section class="wrap section"><div class="callout"><div><p class="eyebrow">Get in touch</p><h2>{heading}</h2><p>{copy}</p></div>{button('Contact JMC','contact.html')}</div></section>'''
def opener(label,title,desc):
    return f'<section class="page-top"><div class="wrap"><p class="eyebrow">{label}</p><h1>{title}</h1><p class="lede">{desc}</p></div></section>'
logolist=[('TVS Credit','1tvscredit.png'),('Bajaj Auto','2BajajAuto.png'),('Bajaj Finserv','3bajajfinserv.png'),('Delhivery','4delhivery.png'),('FincFriends','5fincfriends.png'),('Kotak Mahindra','6.Kotak_Mahindra.png')]
logos=''.join(f'<li>{img(f,n)}</li>' for n,f in logolist)
services=[('headset','Customer experience','Call center and customer support services.','customer'),('ops','Operations management','End-to-end business process support across service lines.','operations'),('chart','Knowledge process outsourcing','Specialist support for knowledge-intensive business processes.','kpo')]
cards=''.join(f'<article class="service-card"><span class="symbol">{icon(ic)}</span><h3>{name}</h3><p>{desc}</p><a class="inline-link" href="services.html#{ref}">Explore {name.lower()}</a></article>' for ic,name,desc,ref in services)
page('home','Outsourcing for customer service and operations','JMC BPO Services offers customer experience management, business operations, call center services and KPO.',f'''
<section class="home-hero"><div class="wrap hero-grid">
<div class="hero-content"><p class="eyebrow">Business &amp; knowledge process outsourcing</p>
<h1>Outsourcing for customer service and operations.</h1>
<p class="lede">JMC BPO supports companies with customer experience, business operations and knowledge process outsourcing.</p>
<div class="actions">{button('Explore our services','services.html')}{button('Contact JMC','contact.html',True)}</div></div>
<figure class="hero-media">{photo('customer-support','A customer support specialist wearing a headset in a modern office',1402,1122,True)}</figure>
</div></section>
<section class="client-strip" aria-labelledby="clients-title"><div class="wrap"><p class="eyebrow" id="clients-title">Selected clients</p><ul class="logo-grid" aria-label="Client logos">{logos}</ul></div></section>
<section class="wrap section"><div class="section-heading"><p class="eyebrow">What we do</p><h2>Support across your business</h2><p>From customer-facing teams to day-to-day operations, choose the support that fits your needs.</p></div><div class="service-grid">{cards}</div></section>
<section class="about-band"><div class="wrap split"><figure class="framed">{photo('operations-meeting','Three professionals discussing their work around a meeting table',1536,1024)}</figure><div><p class="eyebrow">About JMC BPO</p><h2>Outsourcing backed by a team of specialists</h2><p>JMC brings together business process and marketing expertise. We help clients improve how they manage their operations, and our hosted platform helps companies see what their contracts mean for revenue.</p>{button('Get to know JMC','about.html',True)}</div></div></section>
{cta()}''')
collection=['Credit cards','Personal loans','Two-wheeler loans','Auto loans','Tele products','Credit reports','Consumer durable loans','Retail and other finance','Home loans']
def pills(items):return '<ul class="pill-list">'+''.join(f'<li>{escape(x)}</li>' for x in items)+'</ul>'
def checks(items):return '<ul class="check-list">'+''.join(f'<li>{icon("check")}<span>{escape(x)}</span></li>' for x in items)+'</ul>'
page('services','Services and specialisations','Explore JMC BPO’s call center, operations, collections, and IT capabilities.',opener('Our services','Business process outsourcing services','Explore customer experience, operations management, KPO and our specialist collection and IT capabilities.')+f'''
<div class="wrap section service-layout"><aside class="section-index"><p class="eyebrow">On this page</p><nav aria-label="Services on this page"><a href="#customer">Customer experience</a><a href="#operations">Operations management</a><a href="#kpo">Knowledge process outsourcing</a><a href="#collections">Collection services</a><a href="#it">IT capabilities and tools</a></nav></aside>
<div class="detail-stack">
<section id="customer"><span class="symbol">{icon('headset')}</span><h2>Customer experience</h2><p>JMC offers call center services to support your customer-facing operations.</p></section>
<section id="operations"><span class="symbol">{icon('ops')}</span><h2>Operations management</h2><p>Our team provides end-to-end outsourcing and business process support across industries and service lines.</p></section>
<section id="kpo"><span class="symbol">{icon('chart')}</span><h2>Knowledge process outsourcing</h2><p>JMC offers KPO services and a hosted platform that helps companies see their contracts more clearly and understand what those contracts mean for revenue, without investing in their own infrastructure.</p></section>
<section id="collections"><span class="symbol">{icon('check')}</span><h2>Collection services</h2><p>JMC follows up on overdue payments across these products and account types.</p>{pills(collection)}</section>
<section id="it"><span class="symbol">{icon('server')}</span><h2>IT capabilities and tools</h2><div class="two"><div><h3>Technical support</h3>{checks(['Windows and Linux desktop support','Windows and Linux server support','.NET, PHP and Java development','Networking, routing and firewalls'])}</div><div><h3>Operations tools</h3>{checks(['Automated recorded calls','Tools to identify active numbers in databases','Bulk email tools'])}</div></div></section>
</div></div>{cta()}''')
people=[('Sanjeev Chaudhary','Founder','', 'SC'),('Nisha Chaudhary','Director','WhatsAppImage2024-05-28at16.16.02.jpeg','NC'),('Anjali','Director','anjalidirector.jpg','A'),('Shivani Chaudhary','HR & Admin','','SC'),('Ajit Sah','Head of Operations','Ajit.jpg','AS')]
team=''.join(f'<article class="person"><div class="portrait">{img(photo) if photo else f"<span aria-hidden=true>{initials}</span>"}</div><div class="person-copy"><h3>{escape(name)}</h3><p>{escape(role)}</p></div></article>' for name,role,photo,initials in people)
page('about','About and team','Meet the JMC BPO team and learn about its business process outsourcing approach.',opener('About JMC BPO','The people behind<br class="wide-only"> the work','A team of business process and marketing specialists providing outsourcing support to companies across industries.')+f'''
<section class="wrap section split"><div><p class="eyebrow">Our approach</p><h2>Practical support for business operations</h2><p>We provide end-to-end BPO and KPO services that help clients address business challenges and improve management practices.</p><p>Our hosted platform makes it easier to understand contracts and their effect on revenue without the upfront cost of building your own system.</p></div><figure class="framed">{photo('operations-workspace','Two operations specialists talking at a shared desk',1536,1024)}</figure></section>
<section class="vision"><div class="wrap split"><p class="eyebrow">Our vision</p><div><h2>Combine business process design with outsourcing</h2><p>Our goal is to bring together specialists who can design and run business processes that meet the needs of clients and stakeholders.</p></div></div></section>
<section id="team" class="wrap section"><div class="section-heading"><p class="eyebrow">Leadership &amp; operations</p><h2>Meet the team</h2></div><div class="team-grid">{team}</div></section>{cta()}''')
page('contact','Contact','Get in touch with JMC BPO Services in New Delhi by email or phone.',opener('Contact us','Talk to JMC BPO','Get in touch to discuss outsourcing, ask about a service or reach the right team.')+f'''
<section class="wrap section contact-grid">
<div class="contact-main" id="enquiry"><div class="symbol">{icon('mail')}</div>
<h2 id="enquiry-heading">Send an enquiry</h2><p>Tell us what your team needs and how we can reach you.</p>
<p class="form-notice" id="form-notice">FormSubmit processes your enquiry and emails it to JMC BPO. You can also <a href="mailto:management@jmcbpo.com?subject=JMC%20BPO%20services%20enquiry">email JMC</a>.</p>
<form class="enquiry-form" method="post" action="https://formsubmit.co/ajax/management@jmcbpo.com" aria-labelledby="enquiry-heading" aria-describedby="form-notice">
<input type="hidden" name="_subject" value="New JMC BPO website enquiry">
<input type="text" name="_honey" hidden tabindex="-1" autocomplete="off" aria-hidden="true">
<div class="form-fields">
<label>First name <span aria-hidden="true">*</span><input name="first_name" autocomplete="given-name" maxlength="80" required></label>
<label>Last name <span class="optional">(optional)</span><input name="last_name" autocomplete="family-name" maxlength="80"></label>
<label>Phone <span class="optional">(optional)</span><input type="tel" name="phone" autocomplete="tel" maxlength="35"></label>
<label>Email <span aria-hidden="true">*</span><input type="email" name="email" autocomplete="email" maxlength="254" required></label>
<label class="form-wide">Message <span aria-hidden="true">*</span><textarea name="message" rows="5" maxlength="1000" required></textarea></label>
</div>
<button class="btn" type="submit" disabled>Send</button><noscript><p>Enable JavaScript to send an enquiry, or use the email link above.</p></noscript><p class="form-status" role="status" aria-live="polite"></p>
</form></div>
<div class="contact-stack"><article><span class="symbol">{icon('phone')}</span><div><h2>Call the office</h2><a href="tel:+911147528612">011 47528612</a></div></article>
<article><span class="symbol">{icon('pin')}</span><div><h2>Office address</h2><address>TA 104, Okhla Main Road<br>Tughlaqabad Extension<br>New Delhi 110020, India</address><a class="inline-link" href="https://www.google.com/maps/search/?api=1&amp;query=TA+104+Okhla+Main+Road+Tughlaqabad+Extension+New+Delhi+110020">Open in Google Maps</a></div></article>
<article><span class="symbol">{icon('mail')}</span><div><h2>Grievances</h2><a href="mailto:Ajit.sah@jmcbpo.com">Ajit.sah@jmcbpo.com</a></div></article></div>
</section>''')
