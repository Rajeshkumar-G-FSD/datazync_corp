#!/usr/bin/env python3
"""
Generates DataZync's SEO landing pages (services, hospitality, areas, city pages)
and the root sitemap.xml / robots.txt.

Run from the project root:   python3 tools/seo/build_pages.py
Edit the content dictionaries below, then re-run. Output files are plain static HTML.
"""
import json, html, os, datetime

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
SITE = 'https://datazync.com/'
WA = '917806897800'
PHONE_DISPLAY = '+91 780 689 7800'
EMAIL = 'hello@datazync.com'
OG_IMAGE = SITE + 'public/images/datazync-logo-full.jpg'
TODAY = datetime.date.today().isoformat()

def esc(s): return html.escape(s, quote=True)
def wa_link(text): return f'https://wa.me/{WA}?text=' + __import__('urllib.parse').parse.quote(text)

# ───────────────────────── shared bits ─────────────────────────
CITY_PAGES = [  # (slug-city, label)
    ('coimbatore', 'Coimbatore'), ('chennai', 'Chennai'), ('bengaluru', 'Bengaluru'),
    ('kochi', 'Kochi'), ('hyderabad', 'Hyderabad'), ('madurai', 'Madurai'), ('erode', 'Erode'), ('salem', 'Salem'),
]
def city_url(c): return f'web-development-company-{c}.html'

HILL_PAGES = [  # hill-station hospitality + marketing pages
    ('ooty-nilgiris', 'Ooty & Nilgiris'), ('kodaikanal', 'Kodaikanal'), ('yercaud', 'Yercaud'), ('valparai', 'Valparai'),
]
def hill_url(h): return f'hotel-booking-website-{h}.html'
HILL_LINK = {'Ooty': hill_url('ooty-nilgiris'), 'Coonoor': hill_url('ooty-nilgiris'), 'Kotagiri': hill_url('ooty-nilgiris'),
             'Nilgiris': hill_url('ooty-nilgiris'), 'Kodaikanal': hill_url('kodaikanal'), 'Yercaud': hill_url('yercaud'),
             'Valparai': hill_url('valparai')}
SERVICE_PAGES = [('mobile-app-development.html', 'Mobile App Development'),
                 ('hotel-management-software.html', 'Hotel Management Software & Room Booking App')]

HOSPITALITY_CLIENTS = [
    ('Aruvi Cottages', 'public/images/clients/aruvi-cottages.webp', 'Cottage stay'),
    ('Coolspot Cottage', 'public/images/clients/coolspot-cottage.webp', 'Cottage stay'),
    ('Praveen Kudil Cottage', 'public/images/clients/praveen-kudil-cottage.webp', 'Cottage stay'),
    ('Wings Resort', 'public/images/clients/wings-resort.webp', 'Resort'),
    ('Tripiday Holidays', 'public/images/clients/tripiday-holidays.webp', 'Travel & holidays'),
    ('Fun City', 'public/images/clients/fun-city.webp', 'Family entertainment'),
]

ORG_REF = {'@id': SITE + '#organization'}

IG = '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.163c3.204 0 3.584.012 4.85.07 3.252.148 4.771 1.691 4.919 4.919.058 1.265.069 1.645.069 4.849 0 3.205-.012 3.584-.069 4.849-.149 3.225-1.664 4.771-4.919 4.919-1.266.058-1.644.07-4.85.07-3.204 0-3.584-.012-4.849-.07-3.26-.149-4.771-1.699-4.919-4.92-.058-1.265-.07-1.644-.07-4.849 0-3.204.013-3.583.07-4.849.149-3.227 1.664-4.771 4.919-4.919 1.266-.057 1.645-.069 4.849-.069zm0-2.163c-3.259 0-3.667.014-4.947.072-4.358.2-6.78 2.618-6.98 6.98-.059 1.281-.073 1.689-.073 4.948 0 3.259.014 3.668.072 4.948.2 4.358 2.618 6.78 6.98 6.98 1.281.058 1.689.072 4.948.072 3.259 0 3.668-.014 4.948-.072 4.354-.2 6.782-2.618 6.979-6.98.059-1.28.073-1.689.073-4.948 0-3.259-.014-3.667-.072-4.947-.196-4.354-2.617-6.78-6.979-6.98-1.281-.059-1.69-.073-4.949-.073zm0 5.838c-3.403 0-6.162 2.759-6.162 6.162s2.759 6.163 6.162 6.163 6.162-2.759 6.162-6.163c0-3.403-2.759-6.162-6.162-6.162zm0 10.162c-2.209 0-4-1.79-4-4 0-2.209 1.791-4 4-4s4 1.791 4 4c0 2.21-1.791 4-4 4zm6.406-11.845c-.796 0-1.441.645-1.441 1.44s.645 1.44 1.441 1.44c.795 0 1.439-.645 1.439-1.44s-.644-1.44-1.439-1.44z"/></svg>'
FB = '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M24 12.073c0-6.627-5.373-12-12-12s-12 5.373-12 12c0 5.99 4.388 10.954 10.125 11.854v-8.385H7.078v-3.47h3.047V9.43c0-3.007 1.792-4.669 4.533-4.669 1.312 0 2.686.235 2.686.235v2.953H15.83c-1.491 0-1.956.925-1.956 1.874v2.25h3.328l-.532 3.47h-2.796v8.385C19.612 23.027 24 18.062 24 12.073z"/></svg>'
LI = '<svg width="17" height="17" viewBox="0 0 24 24" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>'
WA_SVG = '<svg width="30" height="30" viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413z"/></svg>'

def nav(active=''):
    def a(href, label, key):
        cls = ' class="active"' if key == active else ''
        return f'<li><a href="{href}"{cls}>{label}</a></li>'
    return f'''  <nav>
    <a href="index.html" class="logo-link"><img src="public/images/datazync-logo-round.png" alt="DataZync" class="logo-img" width="44" height="44"></a>
    <ul class="nav-links">
      {a("about.html","About","about")}
      {a("index.html#services","Services","services")}
      {a("mobile-app-development.html","Apps","apps")}
      {a("hotel-management-software.html","Hotel Software","hotelsw")}
      {a("hospitality-website-booking.html","Hospitality","hospitality")}
      {a("digital-marketing-agency.html","Digital Marketing","marketing")}
      {a("areas-we-serve.html","Areas","areas")}
      {a("careers.html","Careers","careers")}
    </ul>
    <a href="index.html#contact" class="nav-cta">Book a Free Call →</a>
  </nav>'''

FOOTER = f'''  <footer>
    <div class="footer-top">
      <div>
        <a href="index.html"><img src="public/images/datazync-logo-round.png" alt="DataZync" class="footer-logo-img" width="56" height="56" loading="lazy"></a>
        <p class="footer-tagline">DataZync — software, website, hospitality booking and digital marketing company in Coimbatore, serving all of South India.</p>
        <div class="social-icons">
          <a href="https://www.instagram.com/worldofrajeshkumar/" target="_blank" rel="noopener" class="social-icon" aria-label="Instagram">{IG}</a>
          <a href="https://www.facebook.com/grajeshkumar88" target="_blank" rel="noopener" class="social-icon" aria-label="Facebook">{FB}</a>
          <a href="https://www.linkedin.com/in/rajeshkumargandroid/" target="_blank" rel="noopener" class="social-icon" aria-label="LinkedIn">{LI}</a>
        </div>
      </div>
      <div class="footer-col">
        <h4>Company</h4>
        <a href="about.html">About Us</a>
        <a href="team.html">Our Team</a>
        <a href="careers.html">Careers</a>
        <a href="deliver.html">How We Deliver</a>
        <a href="areas-we-serve.html">Areas We Serve</a>
      </div>
      <div class="footer-col">
        <h4>Services</h4>
        <a href="web-development-company-coimbatore.html">Website Development</a>
        <a href="mobile-app-development.html">Mobile App Development</a>
        <a href="hotel-management-software.html">Hotel Management Software</a>
        <a href="hotel-management-software.html#booking-app">Room Booking App</a>
        <a href="hospitality-website-booking.html">Hotel &amp; Resort Booking Websites</a>
        <a href="digital-marketing-agency.html">Digital Marketing</a>
        <a href="digital-marketing-agency.html#ads">Meta &amp; Google Ads</a>
      </div>
      <div class="footer-col">
        <h4>Contact</h4>
        <a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp {PHONE_DISPLAY}</a>
        <a href="tel:+{WA}">Call {PHONE_DISPLAY}</a>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="index.html#contact">Book a Free Call</a>
      </div>
    </div>
    <div class="footer-areas">
      <span>Areas we serve:</span>
      {" ".join(f'<a href="{city_url(c)}">{l}</a>' for c, l in CITY_PAGES)}
      {" ".join(f'<a href="{hill_url(h)}">{l}</a>' for h, l in HILL_PAGES)}
      <a href="hospitality-website-booking.html#destinations">Munnar</a>
      <a href="areas-we-serve.html">All South India →</a>
    </div>
    <div class="footer-bottom">
      <p>© {datetime.date.today().year} DataZync. All rights reserved. Coimbatore · Erode · South India</p>
      <div class="footer-links">
        <a href="areas-we-serve.html">Areas We Serve</a>
        <a href="index.html#contact">Contact</a>
      </div>
    </div>
  </footer>'''

def head(title, desc, path, schema, keywords=''):
    url = SITE + path
    kw = f'\n  <meta name="keywords" content="{esc(keywords)}">' if keywords else ''
    return f'''<!DOCTYPE html>
<html lang="en-IN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">{kw}
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <meta name="geo.region" content="IN-TN">
  <meta name="geo.placename" content="Coimbatore">
  <link rel="icon" type="image/png" sizes="48x48" href="public/images/datazync-favicon.png">
  <link rel="apple-touch-icon" sizes="180x180" href="public/images/datazync-apple-touch.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="DataZync">
  <meta property="og:locale" content="en_IN">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{OG_IMAGE}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{OG_IMAGE}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="public/css/pages.css?v=20261221">
  <link rel="stylesheet" href="apple-theme.css?v=20261221">
  <link rel="stylesheet" href="public/css/text-motion.css?v=20261221">
  <script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=2)}
  </script>
</head>
<body>
'''

def tail():
    return f'''
  <a class="wa-float" href="https://wa.me/{WA}?text=Hi%20DataZync%2C%20I%20have%20an%20enquiry" target="_blank" rel="noopener" aria-label="Chat with DataZync on WhatsApp">{WA_SVG}</a>
{FOOTER}
<script src="public/js/text-motion.js?v=20261221"></script>
</body>
</html>
'''

def crumbs_html(items):
    lis = []
    for i, (label, href) in enumerate(items):
        if href and i < len(items) - 1: lis.append(f'<li><a href="{href}">{esc(label)}</a></li>')
        else: lis.append(f'<li aria-current="page">{esc(label)}</li>')
    return f'  <div class="crumbs" role="navigation" aria-label="Breadcrumb"><ol>{"".join(lis)}</ol></div>\n'

def breadcrumb_schema(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': label, 'item': SITE + (href or '')}
        for i, (label, href) in enumerate(items)]}

def faq_schema(faqs):
    return {'@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faqs]}

def faq_html(faqs, title='Frequently asked questions'):
    items = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in faqs)
    return f'''  <section class="lp-section" id="faq">
    <p class="section-label">FAQ</p>
    <h2>{title}</h2>
    <div class="faq">{items}</div>
  </section>
'''

def cards(items, cols='c3'):
    out = []
    for it in items:
        ic, h, p = it[0], it[1], it[2]
        extra = ''
        if len(it) > 3 and it[3]:
            extra = '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in it[3]) + '</ul>'
        out.append(f'<div class="card"><div class="ic" aria-hidden="true">{ic}</div><h3>{esc(h)}</h3><p>{esc(p)}</p>{extra}</div>')
    return f'<div class="grid {cols}">' + ''.join(out) + '</div>'

def steps(items):
    return '<div class="steps">' + ''.join(f'<div class="step"><h3>{esc(h)}</h3><p>{esc(p)}</p></div>' for h, p in items) + '</div>'

def cta(title, text, wa_text):
    return f'''  <section class="cta-band">
    <h2>{title}</h2>
    <p>{esc(text)}</p>
    <div class="lp-ctas">
      <a class="btn btn-wa" href="{wa_link(wa_text)}" target="_blank" rel="noopener">Chat on WhatsApp</a>
      <a class="btn btn-ghost" href="index.html#contact">Get a free consultation</a>
      <a class="btn btn-ghost" href="tel:+{WA}">Call {PHONE_DISPLAY}</a>
    </div>
  </section>
'''

def hero(eyebrow, h1, lead, points, wa_text):
    pts = ''.join(f'<span>{esc(p)}</span>' for p in points)
    return f'''  <header class="lp-hero">
    <span class="lp-eyebrow">{esc(eyebrow)}</span>
    <h1>{h1}</h1>
    <p class="lp-lead">{lead}</p>
    <div class="lp-ctas">
      <a class="btn btn-wa" href="{wa_link(wa_text)}" target="_blank" rel="noopener">{WA_SVG.replace('width="30" height="30"', 'width="18" height="18"')} WhatsApp us</a>
      <a class="btn btn-blue" href="index.html#contact">Free consultation →</a>
    </div>
    <div class="lp-points">{pts}</div>
  </header>
'''

def section(label, h2, body, sub='', alt=False, sid=''):
    idattr = f' id="{sid}"' if sid else ''
    subp = f'<p class="sub">{sub}</p>' if sub else ''
    inner = f'<p class="section-label">{esc(label)}</p><h2>{h2}</h2>{subp}{body}'
    if alt:
        return f'  <section class="lp-section alt"{idattr}><div class="inner">{inner}</div></section>\n'
    return f'  <section class="lp-section"{idattr}>{inner}</section>\n'

def chips(items):
    return '<div class="chips">' + ''.join(
        f'<a class="chip" href="{h}">{esc(l)}</a>' if h else f'<span class="chip">{esc(l)}</span>' for l, h in items) + '</div>'

def clients_html(items):
    return '<div class="clients">' + ''.join(
        f'<div class="client"><img src="{src}" alt="{esc(n)} logo" width="46" height="46" loading="lazy"><div><b>{esc(n)}</b><small>{esc(k)}</small></div></div>'
        for n, src, k in items) + '</div>'

def service_schema(name, desc, path, area, service_type, offers=None):
    s = {'@type': 'Service', '@id': SITE + path + '#service', 'name': name, 'description': desc,
         'serviceType': service_type, 'provider': ORG_REF, 'url': SITE + path,
         'areaServed': [{'@type': 'City' if a not in ('South India', 'India', 'Tamil Nadu', 'Kerala', 'Karnataka', 'Andhra Pradesh', 'Telangana') else 'AdministrativeArea', 'name': a} for a in area]}
    if offers:
        s['hasOfferCatalog'] = {'@type': 'OfferCatalog', 'name': name, 'itemListElement': [
            {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': o}} for o in offers]}
    return s

def webpage_schema(path, title, desc):
    return {'@type': 'WebPage', '@id': SITE + path + '#webpage', 'url': SITE + path, 'name': title,
            'description': desc, 'inLanguage': 'en-IN', 'isPartOf': {'@id': SITE + '#website'},
            'about': ORG_REF, 'dateModified': TODAY}

def write(path, content):
    with open(os.path.join(ROOT, path), 'w', encoding='utf-8') as f: f.write(content)
    print('wrote', path)

# ───────────────────────── Hospitality page ─────────────────────────
DESTINATIONS = [
    ('Ooty', 'Tamil Nadu'), ('Coonoor', 'Tamil Nadu'), ('Kotagiri', 'Tamil Nadu'), ('Kodaikanal', 'Tamil Nadu'),
    ('Yercaud', 'Tamil Nadu'), ('Valparai', 'Tamil Nadu'), ('Yelagiri', 'Tamil Nadu'), ('Rameswaram', 'Tamil Nadu'),
    ('Kanyakumari', 'Tamil Nadu'), ('Mahabalipuram', 'Tamil Nadu'), ('Pondicherry', 'Puducherry'),
    ('Munnar', 'Kerala'), ('Thekkady', 'Kerala'), ('Vagamon', 'Kerala'), ('Wayanad', 'Kerala'),
    ('Alleppey', 'Kerala'), ('Kumarakom', 'Kerala'), ('Varkala', 'Kerala'), ('Kovalam', 'Kerala'), ('Athirappilly', 'Kerala'),
    ('Coorg', 'Karnataka'), ('Chikmagalur', 'Karnataka'), ('Sakleshpur', 'Karnataka'), ('Hampi', 'Karnataka'),
    ('Gokarna', 'Karnataka'), ('Kabini', 'Karnataka'), ('Araku Valley', 'Andhra Pradesh'),
]

def build_hospitality():
    path = 'hospitality-website-booking.html'
    title = 'Hotel, Resort & Homestay Booking Website Development — Ooty, Kodaikanal, Munnar | DataZync'
    desc = ('DataZync builds direct-booking websites for hotels, resorts, cottages and homestays in Ooty, Kodaikanal, '
            'Munnar, Coorg, Wayanad and across South India — live availability, UPI/Razorpay payments, WhatsApp '
            'booking alerts, Google Hotel listing and Meta/Google Ads.')
    faqs = [
        ('How much does a resort or cottage booking website cost?',
         'It depends on the number of room types, languages, payment gateway and whether you need a channel manager. '
         'Small cottages usually start with a simple enquiry-and-payment site, while resorts need a full booking engine. '
         'Message us on WhatsApp with your property details and we will share a fixed quote.'),
        ('Can guests pay online through UPI, cards and net banking?',
         'Yes. We integrate Razorpay, PhonePe, Cashfree or Stripe so guests can pay a full amount or an advance '
         'with UPI, cards, net banking or wallets, and you receive the money directly in your bank account.'),
        ('Will my rooms still be listed on Booking.com, Airbnb, Agoda or MakeMyTrip?',
         'Yes. Your own website works alongside OTAs. We can connect a channel manager so availability stays in sync '
         'and you avoid double bookings, while direct bookings save you the OTA commission.'),
        ('Do you build websites for properties in Ooty, Kodaikanal and Munnar even though you are in Coimbatore?',
         'Yes. Coimbatore is the gateway to the Nilgiris, Kodaikanal and Munnar, and we work with hill-station properties '
         'remotely through WhatsApp and video calls, visiting for photo and video shoots when needed.'),
        ('Can you also shoot photos, cinematic videos and reels of our property?',
         'Yes. We plan and produce property walkthroughs, drone-style cinematic videos and short reels for Instagram and '
         'Facebook, and then run Meta and Google Ads to bring booking enquiries.'),
        ('How long does it take to launch a hotel booking website?',
         'A cottage or homestay site typically goes live in 2–3 weeks once photos and room details are ready. '
         'A multi-property resort with a booking engine and channel manager usually takes 4–6 weeks.'),
    ]
    areas = ['South India'] + [d for d, _ in DESTINATIONS]
    schema = {'@context': 'https://schema.org', '@graph': [
        webpage_schema(path, title, desc),
        breadcrumb_schema([('Home', ''), ('Hospitality Websites', path)]),
        service_schema('Hotel, Resort & Homestay Booking Website Development', desc, path, areas,
                       'Hospitality website and booking engine development',
                       ['Direct booking website', 'Room availability calendar & booking engine', 'UPI / Razorpay payment gateway',
                        'Channel manager & OTA sync', 'Google Hotel / Business Profile setup', 'WhatsApp booking automation',
                        'Cinematic property videos & reels', 'Meta & Google Ads for resorts']),
        faq_schema(faqs)]}

    by_state = {}
    for d, s in DESTINATIONS: by_state.setdefault(s, []).append(d)
    dlink = lambda d: f'<a href="{HILL_LINK[d]}" style="color:#5fd4ff">{esc(d)}</a>' if d in HILL_LINK else esc(d)
    dest_html = ''.join(
        f'<div class="card"><h3>{esc(s)}</h3><p>{", ".join(dlink(d) for d in ds)}</p></div>' for s, ds in by_state.items())

    body = head(title, desc, path, schema,
                'hotel website design Ooty, resort booking website Kodaikanal, homestay website Munnar, cottage website Coorg, '
                'hotel booking engine India, resort website development Coimbatore, hospitality digital marketing South India')
    body += nav('hospitality')
    body += crumbs_html([('Home', 'index.html'), ('Hospitality Websites', None)])
    body += hero('Hotels · Resorts · Cottages · Homestays',
                 'Booking websites that fill rooms in <span class="highlight">Ooty, Kodaikanal &amp; Munnar</span>',
                 'DataZync designs fast, mobile-first websites with a <strong>direct booking engine</strong> for hill-station resorts, '
                 'cottages, homestays, villas and travel agencies across South India — so guests book with you, not only through OTAs.',
                 ['Live room availability', 'UPI & card payments', 'WhatsApp booking alerts', 'OTA & channel-manager sync'],
                 'Hi DataZync, I want a booking website for my property.')
    body += section('What you get', 'Everything a hospitality business needs to take direct bookings', cards([
        ('🛏️', 'Direct booking engine', 'Room types, rates, seasonal pricing, extra-bed and meal plans, coupons and a real-time availability calendar.'),
        ('💳', 'Online payments', 'Razorpay, PhonePe, Cashfree or Stripe — full payment or advance, with GST invoices and instant confirmation emails.'),
        ('💬', 'WhatsApp automation', 'Every booking and enquiry lands on your WhatsApp; guests get confirmation, directions and check-in reminders.'),
        ('🔄', 'OTA & channel manager', 'Keep Booking.com, Airbnb, Agoda, MakeMyTrip and Goibibo in sync to stop double bookings.'),
        ('📍', 'Google visibility', 'Google Business Profile, Google Hotel listing, schema markup and local SEO for “resorts in Ooty”-type searches.'),
        ('🎬', 'Photos, cinematic video & reels', 'Property walkthroughs, aerial-style visuals and reels that show guests exactly what they will experience.'),
        ('📈', 'Meta & Google Ads', 'Weekend and season campaigns targeting families and couples from Chennai, Bengaluru, Coimbatore, Kochi and Hyderabad.'),
        ('🧾', 'Admin dashboard', 'See bookings, guests, payments and occupancy in one place; block dates and update prices yourself.'),
        ('⚡', 'Fast & mobile-first', 'Most travellers book on their phones — pages are lightweight, secure (HTTPS) and built to load quickly on mobile data.'),
    ]))
    body += section('Trusted in hospitality', 'Hospitality &amp; travel brands we work with', clients_html(HOSPITALITY_CLIENTS),
                    'Cottages, resorts, holiday planners and family-entertainment businesses that trust DataZync with their web presence.', alt=True)
    body += section('Destinations', 'Hotel &amp; resort websites across South India’s hill stations and beaches',
                    f'<div class="grid c4">{dest_html}</div>',
                    'We work with properties in every major tourist destination in Tamil Nadu, Kerala, Karnataka and beyond — remotely over WhatsApp '
                    'and video calls from our Coimbatore office, with on-site visits for shoots.', sid='destinations')
    body += section('Why direct bookings', 'Stop giving away 15–25% of every booking',
        '<div class="prose"><p>OTA commissions typically take a large share of every room night. A well-built website with a simple booking '
        'flow, real photos, clear policies and instant WhatsApp support lets repeat guests and referrals book you <strong>directly</strong>.</p>'
        '<p>We combine the website with <strong>Google Business Profile</strong>, <strong>Instagram reels</strong> and targeted '
        '<a href="digital-marketing-agency.html#ads">Meta and Google Ads</a> so that people searching for stays in Ooty, Kodaikanal, Munnar, '
        'Coorg or Wayanad find your property first — and can book in under a minute.</p></div>', alt=True)
    body += section('Process', 'From first call to first booking', steps([
        ('Discovery call', 'We understand your rooms, pricing, seasons, payment preferences and target guests.'),
        ('Design & content', 'Layout, copy, photos and video plan built around your property’s best experiences.'),
        ('Build & integrate', 'Booking engine, payments, WhatsApp, Google profile and analytics connected and tested.'),
        ('Launch & grow', 'Go live, train your team, then run ads and SEO to bring steady direct bookings.'),
    ]))
    body += faq_html(faqs)
    body += cta('Ready to take direct bookings?', 'Tell us about your hotel, resort, cottage or homestay — we will reply on WhatsApp with ideas and a quote.',
                'Hi DataZync, I want a booking website for my resort/cottage.')
    body += tail()
    write(path, body)

# ───────────────────────── Digital marketing page ─────────────────────────
def build_marketing():
    path = 'digital-marketing-agency.html'
    title = 'Digital Marketing Agency in Coimbatore — Meta Ads, Google Ads, Reels & Lead Generation | DataZync'
    desc = ('DataZync is a performance digital marketing agency in Coimbatore for South India: Meta (Facebook & Instagram) Ads, '
            'Google Ads, lead generation, SEO, cinematic brand videos, reels, social media management and WhatsApp marketing.')
    faqs = [
        ('Do you run both Meta Ads and Google Ads?',
         'Yes. We plan, create and manage Facebook and Instagram (Meta) campaigns and Google Search, Performance Max, Display and '
         'YouTube campaigns, with conversion tracking set up through Meta Pixel/Conversions API and Google Tag Manager.'),
        ('What is the minimum ad budget to start generating leads?',
         'Budgets vary by industry and city. Many local businesses start with a modest daily spend to test audiences and creatives, '
         'then scale what works. We recommend a budget during the free consultation after understanding your goals.'),
        ('Do you shoot cinematic videos and reels?',
         'Yes. We script, shoot and edit cinematic brand films, product videos, property walkthroughs and short-form reels '
         'for Instagram, Facebook and YouTube Shorts.'),
        ('Can leads come directly to WhatsApp?',
         'Yes. We use click-to-WhatsApp ads, instant forms and landing pages that push every lead to WhatsApp and a simple '
         'lead sheet or CRM so your team can respond within minutes.'),
        ('Which industries do you work with?',
         'Hospitality and resorts, real estate, clinics and dental care, education and coaching, retail and e-commerce, '
         'manufacturing, textiles, automobile services and local service businesses across South India.'),
        ('Do you provide reports?',
         'Yes. You get regular reports showing spend, leads, cost per lead, bookings or sales, and what we are changing next.'),
    ]
    services = [
        ('Meta Ads (Facebook & Instagram)', 'ads'), ('Google Ads', 'ads'), ('Lead generation', 'leads'),
        ('Search engine optimisation (SEO)', 'seo'), ('Cinematic brand videos', 'video'), ('Instagram reels & short videos', 'video'),
        ('Social media management', 'social'), ('WhatsApp marketing', 'social'), ('Google Business Profile', 'seo'),
    ]
    schema = {'@context': 'https://schema.org', '@graph': [
        webpage_schema(path, title, desc),
        breadcrumb_schema([('Home', ''), ('Digital Marketing', path)]),
        service_schema('Digital Marketing Services', desc, path,
                       ['Coimbatore', 'Erode', 'Salem', 'Ooty', 'Nilgiris', 'Kodaikanal', 'Yercaud', 'Valparai', 'Chennai', 'Bengaluru',
                        'Kochi', 'Hyderabad', 'Madurai', 'Tiruppur', 'Namakkal', 'Pollachi', 'South India'],
                       'Digital marketing', [s for s, _ in services] + ['Landing page design', 'Conversion tracking & analytics']),
        faq_schema(faqs)]}
    body = head(title, desc, path, schema,
                'digital marketing agency Coimbatore, digital marketing Erode, digital marketing Salem, digital marketing Ooty, resort marketing Kodaikanal, '
                'hotel marketing Yercaud, Valparai homestay marketing, Meta ads agency, Facebook ads Coimbatore, Google ads agency Chennai, lead generation company South India, '
                'Instagram reels production, cinematic video production Coimbatore, social media marketing Bengaluru, SEO company Coimbatore')
    body += nav('marketing')
    body += crumbs_html([('Home', 'index.html'), ('Digital Marketing', None)])
    body += hero('Performance Marketing · Content · Lead Generation',
                 'Digital marketing that brings <span class="highlight">real leads</span>, not just likes',
                 'From <strong>Meta and Google Ads</strong> to <strong>cinematic videos and reels</strong>, DataZync plans, creates and runs '
                 'campaigns for businesses in Coimbatore, Chennai, Bengaluru, Kochi, Hyderabad and across South India — with every lead tracked to WhatsApp.',
                 ['Meta & Google Ads', 'Cinematic video & reels', 'SEO & Google Business', 'WhatsApp lead flow'],
                 'Hi DataZync, I want to generate leads with digital marketing.')
    body += section('Paid ads', 'Meta Ads &amp; Google Ads managed end to end', cards([
        ('📣', 'Meta Ads — Facebook & Instagram', 'Lead forms, click-to-WhatsApp, messages, traffic and sales campaigns with tested creatives and audiences.',
         ['Audience research & lookalikes', 'Pixel + Conversions API setup', 'Retargeting website & video viewers']),
        ('🔎', 'Google Ads', 'Capture people already searching for what you sell — search, Performance Max, Display and YouTube.',
         ['Keyword & competitor research', 'Call and WhatsApp extensions', 'Google Tag Manager & GA4 tracking']),
        ('🎯', 'Lead generation funnels', 'Landing pages, instant forms and WhatsApp flows built to turn clicks into qualified enquiries.',
         ['Lead qualification questions', 'Leads in WhatsApp, Sheets or CRM', 'Cost-per-lead optimisation']),
    ]), 'Every campaign starts with tracking, so you know exactly which ad brought which lead.', sid='ads')
    body += section('Content production', 'Cinematic videos, reels &amp; creatives that stop the scroll', cards([
        ('🎬', 'Cinematic brand films', 'Story-driven videos for brands, resorts, real estate, launches and events — scripted, shot and colour-graded.'),
        ('📱', 'Reels & short videos', 'Vertical reels for Instagram, Facebook and YouTube Shorts, designed around hooks, trends and clear calls-to-action.'),
        ('🖼️', 'Ad creatives & design', 'Static and carousel ads, motion posters, thumbnails and festival creatives in your brand style.'),
        ('🏨', 'Property & product shoots', 'Room, food, amenity and product photography and walkthrough videos for websites and ads.'),
        ('✍️', 'Scripts & copywriting', 'Ad copy, captions and video scripts in English, Tamil and Malayalam.'),
        ('🗓️', 'Content calendar', 'A monthly plan of posts, reels and stories aligned with offers, seasons and festivals.'),
    ]), sid='video', alt=True)
    body += section('Organic growth', 'SEO, Google Business Profile &amp; social media', cards([
        ('🌐', 'SEO', 'Technical SEO, on-page optimisation, local landing pages, schema markup and content that ranks for “near me” and city searches.'),
        ('📍', 'Google Business Profile', 'Setup, verification, categories, photos, posts and review strategy to appear in the local map pack.'),
        ('🤝', 'Social media management', 'Consistent posting, community replies and growth on Instagram, Facebook, LinkedIn and YouTube.'),
        ('💬', 'WhatsApp marketing', 'WhatsApp Business setup, catalogues, broadcast campaigns and automated replies for faster responses.'),
    ], 'c2'), sid='seo')
    body += section('Industries', 'Who we help grow', chips([
        ('Hotels, resorts & homestays', 'hospitality-website-booking.html'), ('Real estate & builders', None), ('Clinics & dental care', None),
        ('Schools, colleges & coaching', None), ('Retail & e-commerce', None), ('Textiles & garments', None), ('Manufacturing & industrial', None),
        ('Car wash & automobile', None), ('Photography & events', None), ('Restaurants & cafés', None), ('Travel & tour operators', None)]),
        alt=True)
    body += section('How we work', 'A simple, transparent process', steps([
        ('Audit & goals', 'We review your current website, ads and social pages, and agree on lead, booking or sales targets.'),
        ('Strategy & tracking', 'Audience, offer, budget split and full conversion tracking before any money is spent.'),
        ('Create & launch', 'Videos, reels, creatives and landing pages produced and campaigns launched.'),
        ('Optimise & report', 'Weekly optimisation and clear reports on cost per lead and results.'),
    ]))
    body += section('Locations', 'Digital marketing in every area we serve', chips(
        [(f'Digital marketing {l}', city_url(c) + '#digital-marketing') for c, l in CITY_PAGES] +
        [(f'Resort marketing {l}', hill_url(h) + '#digital-marketing') for h, l in HILL_PAGES]),
        'Meta Ads, Google Ads, SEO, reels and lead generation — targeted to your city, district and customers.', sid='areas')
    for i, (region, cs) in enumerate(REGIONS):
        body += section(f'Digital marketing · {region}', f'Digital marketing agency for {region}',
                        chips([(c, CITY_LINK.get(c)) for c in cs]), alt=(i % 2 == 0))
    body += faq_html(faqs)
    body += cta('Let’s generate leads for your business', 'Share your business and goals on WhatsApp — we will suggest a campaign plan and budget.',
                'Hi DataZync, I need Meta/Google Ads and lead generation.')
    body += tail()
    write(path, body)

# ───────────────────────── City pages ─────────────────────────
CITIES = {
    'coimbatore': dict(
        name='Coimbatore', state='Tamil Nadu', office=True,
        title='Software & Website Development Company in Coimbatore | DataZync',
        desc='DataZync is a Coimbatore software, website and app development company and digital marketing agency. Custom software, '
             'e-commerce, booking websites, Meta & Google Ads, reels and SEO for Coimbatore businesses.',
        lead='Headquartered in Coimbatore, DataZync builds <strong>websites, custom software, mobile apps and automation</strong> and runs '
             '<strong>digital marketing</strong> for businesses across the city — from Gandhipuram, RS Puram, Saibaba Colony, Peelamedu and Saravanampatti '
             'to Mettupalayam, Karamadai, Pollachi and Tiruppur.',
        intro='Coimbatore’s manufacturers, textile exporters, hospitals, schools, retailers and fast-growing startups need technology that works as '
              'hard as they do. Our team works face-to-face with Coimbatore clients — meet us at our office on Karamadai Main Road or we will come to you.',
        industries=['Textile & garment manufacturers', 'Pumps, motors & engineering', 'Hospitals & clinics', 'Schools & colleges',
                    'Real estate developers', 'Retail & showrooms', 'Startups & SaaS', 'Hotels & resorts near the Nilgiris'],
        nearby=['Gandhipuram', 'RS Puram', 'Peelamedu', 'Saravanampatti', 'Saibaba Colony', 'Ganapathy', 'Vadavalli', 'Singanallur',
                'Kovilpalayam', 'Karamadai', 'Mettupalayam', 'Pollachi', 'Tiruppur', 'Annur'],
        extra=('Gateway to the Nilgiris', 'Being an hour from Ooty, Coonoor and Kotagiri, we build a lot of <a href="hospitality-website-booking.html">resort '
               'and cottage booking websites</a> for hill-station properties and handle their shoots and ads.'),
        faqs=[('Where is DataZync’s office in Coimbatore?',
               'Our Coimbatore office is at No.7, Srisendur Guru Prasad Avenue, Karamadai Main Road, Kovil Palayam, SS Kulam, Coimbatore 641107. '
               'Please WhatsApp +91 780 689 7800 before visiting so the right person is available.'),
              ('Do you build ERP, billing or inventory software for Coimbatore manufacturers?',
               'Yes. We build custom ERP modules, billing, inventory, production tracking and dashboards tailored to how your factory actually works.'),
              ('Can you redesign our existing website and improve Google ranking in Coimbatore?',
               'Yes. We redesign for speed and mobile, fix technical SEO, set up Google Business Profile and create local pages so you show up for Coimbatore searches.')]),
    'chennai': dict(
        name='Chennai', state='Tamil Nadu', office=False,
        title='Website & Software Development Company for Chennai Businesses | DataZync',
        desc='DataZync builds websites, custom software, mobile apps and runs Meta & Google Ads for Chennai businesses — OMR, Anna Nagar, '
             'T Nagar, Velachery, Guindy and Tambaram. Remote delivery with WhatsApp and video calls.',
        lead='Chennai businesses work with DataZync for <strong>web development, custom software, mobile apps</strong> and '
             '<strong>performance marketing</strong> — delivered remotely from our Coimbatore team with regular video calls and WhatsApp updates.',
        intro='From IT corridor startups on OMR to retailers in T Nagar and manufacturers in Ambattur and Sriperumbudur, Chennai is fast and competitive. '
              'We help Chennai companies launch quickly, automate operations and generate leads at a sensible cost.',
        industries=['IT & SaaS startups', 'Retail & jewellery', 'Healthcare & diagnostics', 'Education & coaching',
                    'Real estate', 'Logistics & export', 'Automobile & ancillary units', 'Restaurants & cloud kitchens'],
        nearby=['OMR', 'Anna Nagar', 'T Nagar', 'Velachery', 'Adyar', 'Guindy', 'Porur', 'Tambaram', 'Ambattur', 'Sholinganallur',
                'Sriperumbudur', 'Chengalpattu', 'Mahabalipuram', 'ECR'],
        extra=('Weekend getaways from Chennai', 'We run Meta and Google Ads that bring Chennai travellers to resorts in '
               '<a href="hospitality-website-booking.html#destinations">Pondicherry, Mahabalipuram, Yelagiri and Kodaikanal</a>.'),
        faqs=[('Do you have an office in Chennai?',
               'Our team is based in Coimbatore and Erode. We serve Chennai clients remotely through video calls, WhatsApp and shared project boards, '
               'and travel for key workshops when needed.'),
              ('Can you build a SaaS MVP for a Chennai startup?',
               'Yes. We design and build MVPs with web and mobile apps, payments, admin dashboards and cloud hosting, then iterate with you after launch.'),
              ('Do you run Google Ads for Chennai local businesses?',
               'Yes. We run location-targeted search and Performance Max campaigns with call and WhatsApp tracking for Chennai areas you serve.')]),
    'bengaluru': dict(
        name='Bengaluru', state='Karnataka', office=False,
        title='Web & App Development Company for Bengaluru Startups and Businesses | DataZync',
        desc='DataZync builds web apps, mobile apps, custom software and AI automation for Bengaluru startups and businesses, plus Meta & Google Ads, '
             'reels and SEO. Koramangala, Whitefield, HSR Layout, Indiranagar and more.',
        lead='Bengaluru startups and growing companies hire DataZync for <strong>MVPs, web apps, mobile apps and AI automation</strong>, and for '
             '<strong>growth marketing</strong> — senior attention at South India pricing, delivered remotely.',
        intro='Bengaluru moves fast. We work in short sprints with clear demos, so founders and product teams in Koramangala, HSR Layout, Whitefield '
              'and Electronic City always know what is shipping next.',
        industries=['Tech startups & SaaS', 'D2C & e-commerce brands', 'Fintech & edtech', 'Healthtech',
                    'Co-working & real estate', 'Restaurants & cafés', 'Logistics', 'Agencies needing a white-label tech partner'],
        nearby=['Koramangala', 'HSR Layout', 'Indiranagar', 'Whitefield', 'Electronic City', 'Marathahalli', 'Jayanagar', 'JP Nagar',
                'Hebbal', 'Yelahanka', 'Bellandur', 'Sarjapur Road', 'Mysuru', 'Hosur'],
        extra=('Weekend getaways from Bengaluru', 'Resorts and homestays in <a href="hospitality-website-booking.html#destinations">Coorg, '
               'Chikmagalur, Sakleshpur, Kabini and Wayanad</a> use our booking websites and Instagram campaigns to reach Bengaluru travellers.'),
        faqs=[('Can DataZync work as an extended tech team for a Bengaluru startup?',
               'Yes. We can own a full product build or plug into your team for specific modules, with sprint demos and shared repos.'),
              ('Do you build AI chatbots and automation?',
               'Yes. We build AI assistants, WhatsApp chatbots, document automation and workflow integrations with your existing tools.'),
              ('Are you located in Bengaluru?',
               'We are based in Coimbatore, about an hour’s flight from Bengaluru, and work with Bengaluru clients remotely, travelling when needed.')]),
    'kochi': dict(
        name='Kochi', state='Kerala', office=False,
        title='Website, Software & Digital Marketing Company for Kochi and Kerala | DataZync',
        desc='DataZync builds websites, booking engines, custom software and runs Meta & Google Ads for Kochi and Kerala businesses — '
             'Ernakulam, Kakkanad, Edappally, Thrissur, Munnar, Alleppey and more.',
        lead='Kochi and Kerala businesses rely on DataZync for <strong>websites, booking engines, custom software</strong> and '
             '<strong>digital marketing in English and Malayalam</strong> — delivered remotely from Coimbatore, just across the border.',
        intro='Kerala’s economy runs on tourism, exports, healthcare, education and a large NRI audience. We build websites and campaigns that reach '
              'customers in Kerala, across India and in the Gulf.',
        industries=['Resorts, houseboats & homestays', 'Ayurveda centres', 'Hospitals & clinics', 'Seafood & spice exporters',
                    'Education & overseas consultancies', 'Real estate', 'Jewellery & textiles', 'Restaurants'],
        nearby=['Ernakulam', 'Kakkanad', 'Edappally', 'Vyttila', 'Fort Kochi', 'Aluva', 'Kalamassery', 'Thrissur', 'Kottayam',
                'Alleppey', 'Munnar', 'Thekkady', 'Kozhikode', 'Thiruvananthapuram'],
        extra=('Kerala tourism', 'We build <a href="hospitality-website-booking.html">booking websites</a> for properties in Munnar, Thekkady, Vagamon, '
               'Alleppey, Kumarakom, Wayanad and Varkala, and run campaigns to domestic and NRI travellers.'),
        faqs=[('Can you create content and ads in Malayalam?',
               'Yes. We create ad copy, captions and reels in Malayalam and English, and target audiences in Kerala and the Gulf.'),
              ('Do you build websites for Ayurveda resorts and wellness centres?',
               'Yes, including treatment packages, enquiry and booking forms, WhatsApp integration and international payments.'),
              ('Do you have an office in Kochi?',
               'Our office is in Coimbatore, close to Kerala. We serve Kochi clients remotely and visit for shoots and workshops.')]),
    'hyderabad': dict(
        name='Hyderabad', state='Telangana', office=False,
        title='Software, Web & App Development Company for Hyderabad Businesses | DataZync',
        desc='DataZync builds custom software, web and mobile apps, AI automation and runs Meta & Google Ads for Hyderabad businesses — '
             'HITEC City, Gachibowli, Madhapur, Kondapur and Secunderabad.',
        lead='Hyderabad companies partner with DataZync for <strong>custom software, web and mobile apps, cloud and AI automation</strong>, '
             'plus <strong>lead generation campaigns</strong> — with remote delivery, clear milestones and weekly demos.',
        intro='Whether you are a startup in HITEC City, a pharma distributor in Secunderabad or a real-estate developer along the ORR, we help '
              'you replace spreadsheets with software and turn ad spend into measurable enquiries.',
        industries=['IT & product startups', 'Pharma & healthcare', 'Real estate & construction', 'Education & ed-tech',
                    'Retail & e-commerce', 'Logistics & distribution', 'Restaurants', 'Professional services'],
        nearby=['HITEC City', 'Gachibowli', 'Madhapur', 'Kondapur', 'Kukatpally', 'Banjara Hills', 'Jubilee Hills', 'Secunderabad',
                'Begumpet', 'Ameerpet', 'Uppal', 'LB Nagar', 'Warangal', 'Vijayawada'],
        extra=('Andhra Pradesh & Telangana', 'We also work with businesses in Vijayawada, Visakhapatnam, Guntur, Tirupati and Warangal — see '
               '<a href="areas-we-serve.html">all areas we serve</a>.'),
        faqs=[('Can you modernise our legacy software?',
               'Yes. We audit existing systems, plan a safe migration, and rebuild in modern web technology with data moved over carefully.'),
              ('Do you provide Telugu content for ads?',
               'We can produce ad copy and captions in Telugu with native reviewers, alongside English campaigns.'),
              ('Are you based in Hyderabad?',
               'We are based in Coimbatore and serve Hyderabad clients remotely, with visits for important workshops.')]),
    'madurai': dict(
        name='Madurai', state='Tamil Nadu', office=False,
        title='Website Design & Software Company for Madurai Businesses | DataZync',
        desc='DataZync builds websites, billing and custom software, and runs Meta & Google Ads and reels for Madurai, Dindigul, Theni, '
             'Virudhunagar, Sivakasi and Kodaikanal businesses.',
        lead='Madurai and southern Tamil Nadu businesses choose DataZync for <strong>professional websites, billing and custom software</strong> '
             'and <strong>Tamil and English digital marketing</strong> that brings calls and WhatsApp enquiries.',
        intro='From temple-town hotels and textile showrooms to Sivakasi printers and Dindigul manufacturers, we help businesses in the south get '
              'found online and run more efficiently.',
        industries=['Hotels & lodges near the temple', 'Textile & saree showrooms', 'Printing & fireworks (Sivakasi)', 'Hospitals & clinics',
                    'Colleges & schools', 'Jewellery', 'Agri & food processing', 'Travel operators'],
        nearby=['Anna Nagar Madurai', 'KK Nagar', 'Simmakkal', 'Thirunagar', 'Mattuthavani', 'Dindigul', 'Theni', 'Virudhunagar',
                'Sivakasi', 'Karaikudi', 'Ramanathapuram', 'Rameswaram', 'Tirunelveli', 'Kodaikanal'],
        extra=('Kodaikanal & Rameswaram', 'Madurai is the gateway to <a href="hospitality-website-booking.html#destinations">Kodaikanal and Rameswaram</a> — '
               'we build booking websites for hotels and cottages there and run pilgrimage and holiday campaigns.'),
        faqs=[('Do you create Tamil content and ads?',
               'Yes. We write Tamil ad copy, captions and reels scripts, and target audiences by district and language.'),
              ('Can you build billing or inventory software for a Madurai showroom?',
               'Yes. We build GST billing, inventory, customer loyalty and WhatsApp notifications tailored to retail showrooms.'),
              ('Do you have an office in Madurai?',
               'We serve Madurai clients from our Coimbatore and Erode offices, remotely and with visits when required.')]),
    'erode': dict(
        name='Erode', state='Tamil Nadu', office=True,
        title='Website & Software Development Company in Erode | DataZync',
        desc='DataZync has an office in Erode and builds websites, billing and ERP software, mobile apps and runs Meta & Google Ads for Erode, '
             'Perundurai, Gobichettipalayam, Bhavani, Namakkal and Salem businesses.',
        lead='With an office in <strong>Rangampalayam, Erode</strong>, DataZync builds <strong>websites, ERP and billing software, mobile apps</strong> '
             'and runs <strong>digital marketing</strong> for Erode’s textile, turmeric, agriculture and retail businesses.',
        intro='Erode is a powerhouse of handloom and textile trading, turmeric, dairy and agriculture. We help local businesses go digital — '
              'online catalogues, B2B ordering, billing software, and ads that reach buyers across India.',
        industries=['Textile & handloom traders', 'Turmeric & spice traders', 'Dairy & agri businesses', 'Hospitals & clinics',
                    'Schools & engineering colleges', 'Retail & showrooms', 'Transport & logistics', 'Real estate'],
        nearby=['Rangampalayam', 'Perundurai', 'Gobichettipalayam', 'Bhavani', 'Chennimalai', 'Sathyamangalam', 'Kodumudi',
                'Tiruchengode', 'Namakkal', 'Salem', 'Karur', 'Tiruppur'],
        extra=('Salem, Namakkal & Karur', 'We also serve businesses across the Kongu belt — see <a href="areas-we-serve.html">all areas we serve</a>.'),
        faqs=[('Where is DataZync’s office in Erode?',
               'Our Erode office is at No.2/1, 7th Cross, Kumaran Nagar, Rangampalayam, Erode 638009. WhatsApp +91 780 689 7800 before visiting.'),
              ('Can you build a B2B ordering app for textile traders?',
               'Yes. We build catalogue apps with buyer logins, price lists, order tracking and WhatsApp notifications.'),
              ('Do you provide GST billing and inventory software?',
               'Yes, custom-built around your workflow, with reports, multi-branch support and backups.')]),
    'salem': dict(
        name='Salem', state='Tamil Nadu', office=False,
        title='Website, Mobile App & Software Company for Salem Businesses | DataZync',
        desc='DataZync builds websites, mobile apps, billing and ERP software and runs Meta & Google Ads, reels and SEO for Salem, Attur, Omalur, '
             'Mettur, Namakkal, Rasipuram and Yercaud businesses — from our nearby Erode office.',
        lead='Salem businesses work with DataZync for <strong>websites, mobile apps, billing and ERP software</strong> and '
             '<strong>digital marketing that brings calls and WhatsApp enquiries</strong> — served from our Erode office, about 1.5 hours away.',
        intro='Salem is a busy trading and manufacturing hub — sago and starch units, handloom and textile weavers, steel and engineering firms, '
              'silver jewellery makers, mango traders, hospitals and a large education sector. We help these businesses sell online, automate '
              'billing and inventory, and reach new customers with targeted ads.',
        industries=['Sago & starch manufacturers', 'Handloom & textile weavers', 'Steel & engineering units', 'Silver jewellery makers',
                    'Mango & agri traders', 'Hospitals & clinics', 'Engineering & arts colleges', 'Transport & logistics'],
        nearby=['Fairlands', 'Hasthampatti', 'Suramangalam', 'Ammapet', 'Five Roads', 'Attur', 'Omalur', 'Mettur', 'Edappadi',
                'Rasipuram', 'Namakkal', 'Tiruchengode', 'Dharmapuri', 'Yercaud'],
        extra=('Yercaud hotels & homestays', 'Salem is the gateway to Yercaud — we build <a href="hotel-booking-website-yercaud.html">booking websites, '
               'room booking apps and marketing</a> for resorts, cottages and homestays on the Shevaroy hills.'),
        faqs=[('Do you have an office near Salem?',
               'Our nearest office is in Erode (Rangampalayam), and our head office is in Coimbatore. We serve Salem clients in person and over WhatsApp and video calls.'),
              ('Can you build a B2B ordering app for Salem sago or textile traders?',
               'Yes. We build catalogue and ordering apps with dealer logins, price lists, order tracking and WhatsApp notifications.'),
              ('Do you run Tamil ads for Salem businesses?',
               'Yes. We create Tamil and English ad copy and reels, and target Salem, Namakkal, Dharmapuri and nearby districts.')]),
}

OFFICES = {
    'coimbatore': {'streetAddress': 'No.7, Srisendur Guru Prasad Avenue, Karamadai Main Road, Kovil Palayam, SS Kulam',
                   'addressLocality': 'Coimbatore', 'postalCode': '641107'},
    'erode': {'streetAddress': 'No.2/1, 7th Cross, Kumaran Nagar, Rangampalayam', 'addressLocality': 'Erode', 'postalCode': '638009'},
}

def build_city(slug):
    c = CITIES[slug]
    n = c['name']
    path = city_url(slug)
    faqs = c['faqs'] + [
        (f'What services does DataZync offer in {n}?',
         f'Website design and development, e-commerce, hotel and resort booking websites, custom software and ERP, mobile apps, AI automation, '
         f'Meta and Google Ads, lead generation, SEO, cinematic videos, reels and social media management for {n} businesses.'),
        (f'How do I get a quote for a website or software project in {n}?',
         'Send your requirement on WhatsApp to +91 780 689 7800 or fill the free consultation form. We usually reply the same working day with questions and next steps.'),
    ]
    offers = ['Website design & development', 'E-commerce websites', 'Hotel & resort booking websites', 'Custom software & ERP',
              'Mobile app development', 'Hotel management software', 'Room booking app', 'AI & automation', 'Meta Ads', 'Google Ads', 'Lead generation', 'SEO', 'Cinematic video & reels',
              'Social media management']
    graph = [webpage_schema(path, c['title'], c['desc']),
             breadcrumb_schema([('Home', ''), ('Areas We Serve', 'areas-we-serve.html'), (n, path)]),
             service_schema(f'Software, Website & Digital Marketing Services in {n}', c['desc'], path, [n, c['state']],
                            'Software development and digital marketing', offers),
             faq_schema(faqs)]
    if slug in OFFICES:
        graph.append({'@type': 'ProfessionalService', '@id': SITE + path + '#office', 'name': f'DataZync — {n} office',
                      'parentOrganization': ORG_REF, 'url': SITE + path, 'telephone': '+917806897800', 'email': EMAIL,
                      'image': OG_IMAGE, 'priceRange': '₹₹',
                      'address': dict({'@type': 'PostalAddress', 'addressRegion': 'Tamil Nadu', 'addressCountry': 'IN'}, **OFFICES[slug]),
                      'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
                                                     'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'],
                                                     'opens': '09:30', 'closes': '18:30'}],
                      'areaServed': [n] + c['nearby'][:8]})
    schema = {'@context': 'https://schema.org', '@graph': graph}
    kw = (f'software company in {n}, web development company {n}, website design {n}, mobile app development {n}, digital marketing agency {n}, '
          f'digital marketing {n}, Meta ads {n}, Google ads {n}, SEO company {n}, hotel management software {n}, room booking app {n}, DataZync {n}')
    body = head(c['title'], c['desc'], path, schema, kw)
    body += nav('areas')
    body += crumbs_html([('Home', 'index.html'), ('Areas We Serve', 'areas-we-serve.html'), (n, None)])
    eyebrow = f'{n} · {c["state"]}' + (' · Local office' if c['office'] else ' · Remote delivery')
    body += hero(eyebrow, f'Software, website &amp; digital marketing company for <span class="highlight">{n}</span>', c['lead'],
                 ['Custom websites & software', 'Meta & Google Ads', 'Cinematic video & reels', 'WhatsApp support'],
                 f'Hi DataZync, I am from {n} and need help with a project.')
    body += section(f'DataZync in {n}', f'Technology and marketing partner for {n} businesses',
                    f'<div class="prose"><p>{c["intro"]}</p><p>One team handles your <strong>website, software and marketing</strong> together, so the '
                    f'site you launch is already built for SEO, tracking and ads — and every enquiry reaches you on WhatsApp.</p></div>')
    body += section('Services', f'What we build for {n} clients', cards([
        ('🌐', 'Website design & development', 'Fast, mobile-first business websites, landing pages and e-commerce stores, built for Google.'),
        ('🧩', 'Custom software & ERP', 'Billing, inventory, CRM, HR, production and dashboards built around your exact workflow.'),
        ('📱', 'Mobile apps', 'Android and iOS apps for customers, field staff and B2B ordering.'),
        ('🤖', 'AI & automation', 'WhatsApp chatbots, AI assistants and automated reports that save hours every week.'),
        ('📣', 'Meta & Google Ads', 'Lead and sales campaigns with full tracking and clear cost-per-lead reports.'),
        ('🎬', 'Cinematic video & reels', 'Brand films, product videos and reels for Instagram, Facebook and YouTube.'),
    ]), alt=True)
    body += section('Digital marketing', f'Digital marketing in {n}', cards([
        ('📣', f'Meta Ads in {n}', f'Facebook and Instagram lead campaigns targeted to {n} and nearby areas, with click-to-WhatsApp and instant forms.'),
        ('🔎', f'Google Ads in {n}', f'Search and Maps ads that show when people in {n} search for what you sell, with call and WhatsApp tracking.'),
        ('📍', f'Local SEO for {n}', f'Google Business Profile, reviews and local pages so you rank in “near me” and {n} searches.'),
        ('🎬', 'Cinematic video & reels', 'Brand films, product shoots and Instagram reels in English and regional languages.'),
        ('🤝', 'Social media management', 'Monthly content calendar, posting and community replies on Instagram, Facebook and YouTube.'),
        ('🎯', 'Lead generation', 'Landing pages and WhatsApp funnels with weekly cost-per-lead reports.'),
    ]) + f'<p style="margin-top:22px"><a class="btn btn-ghost" href="digital-marketing-agency.html">See all digital marketing services →</a></p>', sid='digital-marketing')
    body += section('Apps & software', f'Mobile apps &amp; booking software for {n}', cards([
        ('📱', 'Mobile app development', f'Android and iOS apps for {n} businesses — customer apps, ordering apps, staff and delivery apps.',
         None),
        ('🏨', 'Hotel management software', 'Front desk, room calendar, GST billing, housekeeping and restaurant POS in one system.', None),
        ('🛎️', 'Room booking app', 'Guests book and pay from their phone; owners manage bookings and occupancy from an app.', None),
    ]) + '<p style="margin-top:22px"><a class="btn btn-ghost" href="mobile-app-development.html">Mobile apps →</a> '
         '<a class="btn btn-ghost" href="hotel-management-software.html">Hotel software &amp; booking app →</a></p>', alt=True)
    body += section('Industries', f'Industries we serve in {n}', chips([(i, None) for i in c['industries']]))
    body += section('Coverage', f'Areas we cover in and around {n}', chips([(a, HILL_LINK.get(a)) for a in c['nearby']]), alt=True)
    t, txt = c['extra']
    body += section('Also', t, f'<div class="prose"><p>{txt}</p></div>')
    if c['office']:
        a = OFFICES[slug]
        body += section('Visit us', f'Our {n} office',
                        f'<div class="card" style="max-width:640px"><h3>DataZync — {n}</h3><p>{esc(a["streetAddress"])}, {esc(a["addressLocality"])}, Tamil Nadu {a["postalCode"]}</p>'
                        f'<p style="margin-top:10px">Mon–Sat · WhatsApp / call <a href="tel:+{WA}">{PHONE_DISPLAY}</a> before visiting.</p></div>', alt=True)
    others = [(f'{l}', city_url(s)) for s, l in CITY_PAGES if s != slug] + [(l, hill_url(h)) for h, l in HILL_PAGES]
    body += section('Nearby', 'We also work with businesses in', chips(others + [('All South India', 'areas-we-serve.html')]))
    body += faq_html(faqs, f'Questions from {n} businesses')
    body += cta(f'Start your project in {n}', 'Tell us what you need — website, software, app or marketing — and get a free consultation on WhatsApp.',
                f'Hi DataZync, I am from {n}. I need help with a website/software/marketing project.')
    body += tail()
    write(path, body)

# ───────────────────────── Areas hub ─────────────────────────
REGIONS = [
    ('Tamil Nadu', ['Coimbatore', 'Chennai', 'Madurai', 'Erode', 'Tiruppur', 'Salem', 'Trichy (Tiruchirappalli)', 'Tirunelveli', 'Thoothukudi',
                    'Vellore', 'Hosur', 'Karur', 'Namakkal', 'Dindigul', 'Thanjavur', 'Kanchipuram', 'Nagercoil', 'Pollachi',
                    'Ooty', 'Coonoor', 'Kotagiri', 'Kodaikanal', 'Yercaud', 'Valparai']),
    ('Kerala', ['Kochi', 'Thiruvananthapuram', 'Kozhikode', 'Thrissur', 'Palakkad', 'Kottayam', 'Kollam', 'Kannur', 'Malappuram', 'Alappuzha', 'Munnar', 'Wayanad']),
    ('Karnataka', ['Bengaluru', 'Mysuru', 'Mangaluru', 'Hubballi–Dharwad', 'Belagavi', 'Udupi', 'Shivamogga', 'Coorg (Madikeri)', 'Chikmagalur']),
    ('Telangana & Andhra Pradesh', ['Hyderabad', 'Warangal', 'Visakhapatnam', 'Vijayawada', 'Guntur', 'Tirupati', 'Nellore', 'Kurnool', 'Rajahmundry']),
    ('Puducherry', ['Pondicherry', 'Karaikal']),
]
CITY_LINK = {l: city_url(s) for s, l in CITY_PAGES}
CITY_LINK.update(HILL_LINK)
CITY_LINK.update({'Munnar': 'hospitality-website-booking.html#destinations', 'Wayanad': 'hospitality-website-booking.html#destinations',
                  'Coorg (Madikeri)': 'hospitality-website-booking.html#destinations', 'Chikmagalur': 'hospitality-website-booking.html#destinations'})

def build_areas():
    path = 'areas-we-serve.html'
    title = 'Areas We Serve — Software, Website & Digital Marketing Across South India | DataZync'
    desc = ('DataZync serves businesses across South India from Coimbatore and Erode: Chennai, Bengaluru, Kochi, Hyderabad, Madurai, Tiruppur, '
            'Salem, Trichy, Mysuru, Mangaluru, Thiruvananthapuram, Visakhapatnam, Vijayawada, Pondicherry and more.')
    faqs = [
        ('Do you work with clients outside Coimbatore?',
         'Yes. Most of our projects are delivered remotely over WhatsApp, video calls and shared project boards, so location is never a barrier. '
         'We visit in person for shoots and important workshops.'),
        ('Which languages do you support?',
         'We work in English and Tamil, and create marketing content in Malayalam, Kannada and Telugu with native reviewers.'),
        ('Do you work with businesses outside South India or abroad?',
         'Yes. We also work with clients across India and with NRI-owned businesses in the Gulf, UK and USA.'),
    ]
    all_cities = [c for _, cs in REGIONS for c in cs]
    schema = {'@context': 'https://schema.org', '@graph': [
        webpage_schema(path, title, desc),
        breadcrumb_schema([('Home', ''), ('Areas We Serve', path)]),
        service_schema('Software, Website & Digital Marketing Services across South India', desc, path,
                       ['South India', 'Tamil Nadu', 'Kerala', 'Karnataka', 'Telangana', 'Andhra Pradesh'] + all_cities,
                       'Software development and digital marketing'),
        faq_schema(faqs)]}
    body = head(title, desc, path, schema,
                'software company South India, web development company Tamil Nadu, website design Kerala, app development Karnataka, '
                'digital marketing agency South India, DataZync')
    body += nav('areas')
    body += crumbs_html([('Home', 'index.html'), ('Areas We Serve', None)])
    body += hero('Coimbatore · Erode · All of South India',
                 'Serving businesses across <span class="highlight">South India</span>',
                 'From our offices in <strong>Coimbatore</strong> and <strong>Erode</strong>, DataZync delivers websites, software, apps, hospitality '
                 'booking systems and digital marketing to clients in every major South Indian city and tourist destination.',
                 ['Tamil Nadu', 'Kerala', 'Karnataka', 'Telangana & Andhra', 'Puducherry'],
                 'Hi DataZync, I would like to discuss a project.')
    body += section('City pages', 'Main cities', '<div class="grid c4">' + ''.join(
        f'<a class="card" href="{city_url(s)}"><h3>{l}</h3><p>Websites, software, apps &amp; marketing for {l} businesses.</p><span class="more">View {l} →</span></a>'
        for s, l in CITY_PAGES) + '</div>')
    body += section('Hill stations', 'Hotel booking websites, room booking apps &amp; marketing for hill stations', '<div class="grid c4">' + ''.join(
        f'<a class="card" href="{hill_url(h)}"><h3>{l}</h3><p>Booking websites, room booking apps, hotel software &amp; tourism marketing.</p><span class="more">View {l} →</span></a>'
        for h, l in HILL_PAGES) + '</div>', alt=True)
    for i, (region, cs) in enumerate(REGIONS):
        body += section(region, f'{region}', chips([(c, CITY_LINK.get(c)) for c in cs]), alt=(i % 2 == 0))
    body += section('Services', 'What we deliver everywhere', cards([
        ('🌐', 'Websites & e-commerce', 'Business websites, online stores and landing pages.'),
        ('🏨', 'Hospitality booking websites', 'Direct booking engines for hotels, resorts, cottages and homestays.'),
        ('🧩', 'Software, ERP & apps', 'Custom software, mobile apps and AI automation.'),
        ('📣', 'Meta & Google Ads', 'Lead generation and sales campaigns.'),
        ('🎬', 'Cinematic video & reels', 'Brand films, reels and ad creatives.'),
        ('🔎', 'SEO & Google Business', 'Rank on Google search and maps in your city.'),
    ]))
    body += faq_html(faqs)
    body += cta('Wherever you are in South India', 'Message us on WhatsApp — we will set up a free video consultation at a time that suits you.',
                'Hi DataZync, I would like a free consultation.')
    body += tail()
    write(path, body)

# ───────────────────────── Hill-station pages ─────────────────────────
HILLS = {
    'ooty-nilgiris': dict(
        name='Ooty & Nilgiris', short='Ooty', district='The Nilgiris',
        title='Hotel Booking Website, Room Booking App & Digital Marketing in Ooty, Nilgiris | DataZync',
        desc='DataZync builds hotel and resort booking websites, room booking apps and hotel management software, and runs Meta & Google Ads '
             'for hotels, cottages and homestays in Ooty, Coonoor, Kotagiri, Gudalur and Masinagudi — from Coimbatore, just below the Nilgiris.',
        lead='From heritage bungalows in Ooty and tea-estate stays in Coonoor to forest resorts in Masinagudi, DataZync helps Nilgiris properties take '
             '<strong>direct bookings</strong> with a fast website, a <strong>room booking app</strong>, <strong>hotel management software</strong> and '
             '<strong>digital marketing</strong> that reaches travellers before they open an OTA.',
        intro='The Nilgiris draws families and couples all year — summer crowds from Chennai and Bengaluru, monsoon weekenders from Kerala and '
              'Coimbatore, and the flower show season in May. Our Coimbatore office is about two to three hours down the ghat road, so we can visit '
              'your property for photos and video and stay on call for everything else.',
        areas=['Ooty town', 'Charring Cross', 'Fern Hill', 'Lovedale', 'Coonoor', 'Wellington', 'Kotagiri', 'Ketti', 'Emerald', 'Avalanche',
               'Gudalur', 'Masinagudi', 'Mudumalai', 'Kundah'],
        stays=['Heritage bungalows', 'Tea-estate stays', 'Cottages', 'Homestays', 'Resorts', 'Forest & jungle resorts', 'Budget hotels', 'Villas'],
        sources=['Coimbatore', 'Chennai', 'Bengaluru', 'Kochi', 'Mysuru', 'Tiruppur', 'Madurai'],
        local=('Beyond hotels', 'We also build websites and online stores for Nilgiris businesses — <strong>tea and homemade chocolate</strong> brands, '
               'eucalyptus and essential-oil sellers, schools, travel operators and taxi services — and run ads that sell to customers across India.'),
        faqs=[('Can you build a booking website for my Ooty cottage with only 3–4 rooms?',
               'Yes. Small cottages and homestays get a simple, affordable site with room photos, a calendar, UPI payments and WhatsApp booking alerts. '
               'You can add a full booking engine later as you grow.'),
              ('Can you target tourists from Bengaluru and Chennai with ads?',
               'Yes. We run Meta and Google Ads by city, season and audience — for example families from Bengaluru for May holidays or couples from Chennai for long weekends.'),
              ('Do you visit Ooty, Coonoor or Kotagiri for photo and video shoots?',
               'Yes. Our team travels up from Coimbatore for property shoots, cinematic videos and reels.')]),
    'kodaikanal': dict(
        name='Kodaikanal', short='Kodaikanal', district='Dindigul district',
        title='Hotel & Cottage Booking Website, Room Booking App & Digital Marketing in Kodaikanal | DataZync',
        desc='DataZync builds booking websites, room booking apps and hotel management software, and runs Meta & Google Ads, reels and SEO for '
             'hotels, cottages, villas and homestays in Kodaikanal, Vattakanal, Poombarai, Mannavanur and the Palani hills.',
        lead='Kodaikanal properties use DataZync for <strong>booking websites</strong>, a <strong>room booking app</strong>, '
             '<strong>hotel management software</strong> and <strong>digital marketing</strong> that brings direct bookings from Madurai, Chennai, '
             'Coimbatore, Bengaluru and Kerala.',
        intro='“Princess of hill stations” travellers plan around the lake, Coaker’s Walk, Pillar Rocks and misty valley views — and they compare '
              'stays on their phones. A fast website with real photos, clear prices and instant WhatsApp replies turns those visitors into bookings, '
              'while reels and ads keep your property in front of them all season.',
        areas=['Kodai lake area', 'Coaker’s Walk', 'Anantha Giri', 'Vattakanal', 'Pambarpuram', 'Observatory', 'Poombarai', 'Mannavanur',
               'Kookal', 'Perumal Malai', 'Vilpatti', 'Pallangi', 'Shenbaganur', 'Kodai Road'],
        stays=['Cottages', 'Villas', 'Homestays', 'Resorts', 'Budget hotels', 'Camping & farm stays', 'Backpacker hostels', 'Service apartments'],
        sources=['Madurai', 'Chennai', 'Coimbatore', 'Bengaluru', 'Trichy', 'Kochi', 'Dindigul'],
        local=('Beyond hotels', 'We also help Kodaikanal businesses selling <strong>homemade chocolates, eucalyptus oil, spices and plums</strong> '
               'go online with e-commerce websites, Instagram shops and ads, plus websites for schools, cafés and travel operators.'),
        faqs=[('Do you build websites for Kodaikanal villas and homestays?',
               'Yes — from single villas to multi-cottage properties, with galleries, room-wise pricing, UPI payments and WhatsApp booking alerts.'),
              ('Can you help us rank on Google for “cottages in Kodaikanal”?',
               'We set up and optimise your Google Business Profile, add hotel schema to your site, create location content and build reviews. Rankings depend on '
               'competition and reviews, so we focus on steady improvement you can measure.'),
              ('Can guests from Madurai and Chennai be targeted in ads?',
               'Yes. We run city-targeted Meta and Google Ads with seasonal offers for weekends, school holidays and festival breaks.')]),
    'yercaud': dict(
        name='Yercaud', short='Yercaud', district='Salem district',
        title='Resort & Homestay Booking Website, Room Booking App & Digital Marketing in Yercaud | DataZync',
        desc='DataZync builds booking websites, room booking apps and hotel management software, and runs Meta & Google Ads for resorts, '
             'coffee-estate stays, cottages and homestays in Yercaud and the Shevaroy hills, near Salem.',
        lead='Yercaud resorts, coffee-estate stays and homestays use DataZync for <strong>booking websites</strong>, a <strong>room booking app</strong>, '
             '<strong>hotel management software</strong> and <strong>digital marketing</strong> aimed at weekend travellers from Salem, Bengaluru, Chennai and Coimbatore.',
        intro='Yercaud is a short drive up the ghat from Salem and an easy weekend trip from Bengaluru and Chennai, so most bookings are last-minute '
              'and mobile. We build fast pages with live availability and instant WhatsApp confirmation, and run weekend campaigns timed for Friday '
              'evenings. Our Erode office is about two hours away.',
        areas=['Yercaud lake', 'Lady’s Seat', 'Pagoda Point', 'Killiyur', 'Nagalur', 'Vellakadai', 'Montfort area', 'Shevaroy temple road',
               'Semmanatham', 'Maramangalam', 'Salem foothills', 'Kuppanur road'],
        stays=['Coffee-estate stays', 'Resorts', 'Cottages', 'Homestays', 'Budget hotels', 'Villas', 'Corporate retreat venues', 'Camping'],
        sources=['Salem', 'Bengaluru', 'Chennai', 'Coimbatore', 'Erode', 'Hosur', 'Namakkal'],
        local=('Beyond hotels', 'We also build websites and ads for Yercaud <strong>coffee, pepper and spice</strong> sellers, and for event venues '
               'that host weddings, corporate offsites and school trips.'),
        faqs=[('Do you work with resorts in Yercaud?',
               'Yes. We build booking websites, room booking apps and hotel software for Yercaud resorts, estates and homestays, and run weekend ad campaigns.'),
              ('Can you market our property for corporate offsites?',
               'Yes. We create corporate packages, landing pages and LinkedIn/Google campaigns aimed at Bengaluru, Chennai and Salem companies.'),
              ('How far is your office from Yercaud?',
               'Our Erode office is roughly two hours away and our Coimbatore head office about four hours. Most work happens on WhatsApp and video calls, with visits for shoots.')]),
    'valparai': dict(
        name='Valparai', short='Valparai', district='Coimbatore district',
        title='Homestay & Resort Booking Website, Room Booking App & Digital Marketing in Valparai | DataZync',
        desc='DataZync builds booking websites, room booking apps and hotel management software, and runs Meta & Google Ads for homestays, '
             'tea-estate bungalows and resorts in Valparai, Sholayar, Aliyar and Pollachi — from our Coimbatore office.',
        lead='Valparai’s tea-estate bungalows, wildlife homestays and resorts use DataZync for <strong>booking websites</strong>, a '
             '<strong>room booking app</strong>, <strong>hotel management software</strong> and <strong>digital marketing</strong> that reaches '
             'nature lovers from Coimbatore, Kerala, Bengaluru and Chennai.',
        intro='With 40 hairpin bends, tea gardens, Sholayar dam and the Athirappilly route, Valparai attracts travellers who plan carefully and want '
              'clear directions, honest photos and quick answers. We give your property a lightweight website that loads on weak mobile signal, '
              'WhatsApp-first booking, and reels that show the drive, the estates and the wildlife.',
        areas=['Valparai town', 'Sholayar', 'Aliyar', 'Monkey Falls', 'Attakatti', 'Akkamalai', 'Nallamudi', 'Chinnakallar', 'Upper Sholayar',
               'Malakkiparai', 'Pollachi', 'Topslip', 'Anamalai', 'Athirappilly route'],
        stays=['Tea-estate bungalows', 'Homestays', 'Resorts', 'Cottages', 'Eco & wildlife stays', 'Budget lodges', 'Group stays'],
        sources=['Coimbatore', 'Pollachi', 'Tiruppur', 'Kochi', 'Thrissur', 'Bengaluru', 'Chennai'],
        local=('Beyond hotels', 'We also help Pollachi and Valparai businesses — <strong>coconut and tea traders, taxi and jeep safari operators</strong>, '
               'shops and schools — with websites, apps and local ads.'),
        faqs=[('Will the website work on slow mobile networks in Valparai?',
               'Yes. We keep pages very light, compress images and make WhatsApp the main booking channel, so guests can enquire even on weak signal.'),
              ('Can you help with guests coming from Kerala via Athirappilly?',
               'Yes. We run Malayalam and English campaigns targeting Thrissur, Kochi and Palakkad, alongside Tamil Nadu cities.'),
              ('Are you close to Valparai?',
               'Our Coimbatore office is about three hours from Valparai via Pollachi, so we can visit for shoots and setup.')]),
}

def build_hill(slug):
    h = HILLS[slug]; n = h['name']; path = hill_url(slug)
    faqs = h['faqs'] + [
        (f'What does a hotel management software do for a {h["short"]} property?',
         'It manages your room calendar, bookings from all channels, check-in and check-out, GST invoices, housekeeping status, restaurant bills '
         'and daily reports — on desktop and mobile, so you can run the property even when you are away.'),
        (f'How do I start with DataZync in {h["short"]}?',
         'WhatsApp +91 780 689 7800 with your property name, number of rooms and what you need. We share ideas and a quote, usually the same working day.'),
    ]
    offers = ['Hotel & resort booking website', 'Room booking app', 'Hotel management software (PMS)', 'Channel manager & OTA sync',
              'Google Business Profile & hotel SEO', 'Meta Ads', 'Google Ads', 'Cinematic property video & reels', 'Social media management',
              'Website & e-commerce for local businesses']
    schema = {'@context': 'https://schema.org', '@graph': [
        webpage_schema(path, h['title'], h['desc']),
        breadcrumb_schema([('Home', ''), ('Hospitality Websites', 'hospitality-website-booking.html'), (n, path)]),
        service_schema(f'Hotel Booking Website, Room Booking App & Digital Marketing in {n}', h['desc'], path,
                       [h['short'], h['district'], 'Tamil Nadu'] + h['areas'][:8], 'Hospitality software and digital marketing', offers),
        faq_schema(faqs)]}
    sh = h['short']
    kw = (f'hotel booking website {sh}, resort website {sh}, cottage website {sh}, homestay website {sh}, room booking app {sh}, '
          f'hotel management software {sh}, digital marketing {sh}, Meta ads for resorts {sh}, hotel SEO {sh}, DataZync {sh}')
    body = head(h['title'], h['desc'], path, schema, kw)
    body += nav('hospitality')
    body += crumbs_html([('Home', 'index.html'), ('Hospitality Websites', 'hospitality-website-booking.html'), (n, None)])
    body += hero(f'{n} · {h["district"]}',
                 f'Booking websites, room booking apps &amp; marketing for <span class="highlight">{n}</span> stays',
                 h['lead'], ['Direct booking website', 'Room booking app', 'Hotel management software', 'Meta & Google Ads'],
                 f'Hi DataZync, I have a property in {sh} and need a booking website / marketing.')
    body += section(f'DataZync in {sh}', f'Fill more rooms in {sh} — with fewer OTA commissions',
                    f'<div class="prose"><p>{h["intro"]}</p><p>Everything is connected: the <strong>website</strong> takes bookings, the '
                    '<strong>hotel software</strong> keeps rooms and bills in order, the <strong>app</strong> puts it on your phone, and our '
                    '<strong>marketing</strong> brings the guests.</p></div>')
    body += section('What you get', f'Hospitality technology for {sh}', cards([
        ('🌐', 'Hotel booking website', 'Room types, seasonal rates, gallery, map, reviews and a booking calendar with UPI and card payments.'),
        ('🛎️', 'Room booking app', 'Guests book from their phone; you get instant alerts and manage bookings from an owner app.'),
        ('🏨', 'Hotel management software', 'Front desk, check-in/out, GST invoices, housekeeping, restaurant KOT and daily reports.'),
        ('🔄', 'OTA & channel manager', 'Sync availability with Booking.com, Airbnb, Agoda, MakeMyTrip and Goibibo to avoid double bookings.'),
        ('📍', 'Google Maps & hotel SEO', f'Google Business Profile, hotel schema and content for searches like “stay in {sh}”.'),
        ('💬', 'WhatsApp booking flow', 'Enquiry → quote → payment link → confirmation, all on WhatsApp.'),
    ]), alt=True)
    body += section('Digital marketing', f'Digital marketing for {sh} hotels, resorts &amp; homestays', cards([
        ('📣', 'Meta Ads', f'Facebook and Instagram campaigns aimed at travellers from {", ".join(h["sources"][:4])} with seasonal offers.'),
        ('🔎', 'Google Ads', f'Search ads for “resorts in {sh}”, “{sh} cottages” and similar searches, with call and WhatsApp tracking.'),
        ('🎬', 'Cinematic video & reels', 'Property walkthroughs, aerial-style views, food and experience reels for Instagram and YouTube.'),
        ('⭐', 'Reviews & reputation', 'Simple review requests after checkout to grow ratings on Google and OTAs.'),
        ('🤝', 'Social media management', 'Posts, stories and replies that keep your property visible all season.'),
        ('📊', 'Booking reports', 'See which ads and posts brought enquiries and bookings, every month.'),
    ]), sid='digital-marketing')
    body += section('Stay types', f'Properties we work with in {sh}', chips([(x, None) for x in h['stays']]), alt=True)
    body += section('Coverage', f'Areas we cover in and around {sh}', chips([(x, None) for x in h['areas']]))
    body += section('Where guests come from', 'We target travellers from', chips([(c, city_url(dict((l, s) for s, l in CITY_PAGES)[c]) if c in dict((l, s) for s, l in CITY_PAGES) else None) for c in h['sources']]), alt=True)
    body += section('Clients', 'Hospitality &amp; travel brands that trust DataZync', clients_html(HOSPITALITY_CLIENTS))
    t, txt = h['local']
    body += section('Local businesses', t, f'<div class="prose"><p>{txt}</p></div>', alt=True)
    others = [(l, hill_url(x)) for x, l in HILL_PAGES if x != slug] + [('Munnar, Coorg & more', 'hospitality-website-booking.html#destinations')]
    body += section('More hill stations', 'We also work in', chips(others))
    body += faq_html(faqs, f'Questions from {sh} property owners')
    body += cta(f'Get more direct bookings in {sh}', 'Share your property details on WhatsApp — we will suggest a website, app and marketing plan with a clear quote.',
                f'Hi DataZync, I have a property in {sh}. I need a booking website / room booking app / marketing.')
    body += tail()
    write(path, body)

# ───────────────────────── Service pages ─────────────────────────
ALL_AREA_CHIPS = [(l, city_url(s)) for s, l in CITY_PAGES] + [(l, hill_url(h)) for h, l in HILL_PAGES] + [('All South India', 'areas-we-serve.html')]

def build_mobile_app():
    path = 'mobile-app-development.html'
    title = 'Mobile App Development Company in Coimbatore — Android & iOS Apps | DataZync'
    desc = ('DataZync builds Android and iOS mobile apps in Coimbatore for businesses across South India — booking apps, e-commerce and '
            'delivery apps, B2B ordering, school, clinic and field-staff apps, with admin dashboards, payments and WhatsApp alerts.')
    faqs = [
        ('How much does it cost to build a mobile app?',
         'It depends on screens, user types, integrations and whether you need Android, iOS or both. We break the app into clear modules and '
         'share a fixed quote after a free requirement call.'),
        ('How long does it take to build an app?',
         'A focused first version (MVP) usually takes 6–10 weeks. Larger apps with multiple user roles and integrations take longer — we share a timeline before starting.'),
        ('Do you publish the app on Google Play and the App Store?',
         'Yes. We prepare store listings, screenshots and privacy details, and publish under your own developer accounts so you own the app.'),
        ('Will I get an admin panel to manage the app?',
         'Yes. Every app comes with a web admin dashboard to manage users, orders or bookings, content and reports.'),
        ('Do you provide support after launch?',
         'Yes. We offer maintenance plans for bug fixes, OS updates, new features and server monitoring.'),
    ]
    schema = {'@context': 'https://schema.org', '@graph': [
        webpage_schema(path, title, desc),
        breadcrumb_schema([('Home', ''), ('Mobile App Development', path)]),
        service_schema('Mobile App Development', desc, path,
                       ['Coimbatore', 'Erode', 'Salem', 'Chennai', 'Bengaluru', 'Kochi', 'Hyderabad', 'Madurai', 'Ooty', 'Kodaikanal', 'South India'],
                       'Mobile application development',
                       ['Android app development', 'iOS app development', 'Cross-platform apps', 'Room booking app', 'E-commerce & delivery apps',
                        'B2B ordering apps', 'School & college apps', 'Clinic & appointment apps', 'Field staff & attendance apps', 'Admin dashboard & APIs']),
        faq_schema(faqs)]}
    body = head(title, desc, path, schema,
                'mobile app development Coimbatore, app development company Coimbatore, Android app development, iOS app development, '
                'app developers Erode, app development Salem, room booking app, delivery app development, DataZync')
    body += nav('apps')
    body += crumbs_html([('Home', 'index.html'), ('Mobile App Development', None)])
    body += hero('Android · iOS · Admin dashboards',
                 'Mobile app development for <span class="highlight">growing businesses</span>',
                 'DataZync designs and builds <strong>Android and iOS apps</strong> — booking, ordering, delivery, education, healthcare and staff apps — '
                 'with a web admin panel, online payments and WhatsApp notifications. Built in Coimbatore for businesses across South India.',
                 ['Android & iOS', 'Admin dashboard', 'UPI & card payments', 'Play Store & App Store publishing'],
                 'Hi DataZync, I want to build a mobile app.')
    body += section('Apps we build', 'Apps for every kind of business', cards([
        ('🛎️', 'Room & hotel booking apps', 'Guest booking app plus owner app with room calendar, payments and alerts.'),
        ('🛒', 'E-commerce & delivery apps', 'Product catalogue, cart, payments, order tracking and delivery partner app.'),
        ('🏭', 'B2B ordering apps', 'Dealer logins, price lists, bulk orders and dispatch status for manufacturers and traders.'),
        ('🎓', 'School & college apps', 'Attendance, homework, fees, circulars and parent communication.'),
        ('🏥', 'Clinic & appointment apps', 'Doctor schedules, appointment booking, reminders and prescriptions.'),
        ('🧑‍🔧', 'Field staff & attendance apps', 'GPS check-in, tasks, photos, expense claims and live dashboards.'),
        ('🚕', 'Taxi, travel & tour apps', 'Trip booking, driver assignment, fare calculation and payments.'),
        ('🍽️', 'Restaurant & food apps', 'Menu, table booking, online orders and kitchen display.'),
        ('🤖', 'AI-powered apps', 'Chat assistants, smart search and automation built into your app.'),
    ]), alt=True)
    body += section('Every app includes', 'Built to launch, built to last', cards([
        ('🎨', 'UI/UX design', 'Clickable prototype approved before development starts.'),
        ('🧭', 'Admin dashboard', 'Manage users, content, orders, bookings and reports from the web.'),
        ('💳', 'Payments', 'Razorpay, PhonePe, Cashfree or Stripe with UPI, cards and wallets.'),
        ('🔔', 'Notifications', 'Push notifications, SMS and WhatsApp alerts.'),
        ('🔐', 'Security', 'Secure login (OTP), role-based access and encrypted data.'),
        ('🚀', 'Store publishing', 'Play Store and App Store listing and release support.'),
    ], 'c3'))
    body += section('Process', 'How we build your app', steps([
        ('Requirement call', 'We understand users, features and goals, and split the app into modules.'),
        ('Design & prototype', 'Screens designed and shared as a clickable prototype.'),
        ('Build & test', 'Weekly builds you can install and test on your own phone.'),
        ('Launch & support', 'Publish to the stores, train your team and keep improving.'),
    ]), alt=True)
    body += section('Areas', 'Mobile app development across South India', chips(ALL_AREA_CHIPS))
    body += faq_html(faqs)
    body += cta('Have an app idea?', 'Share it on WhatsApp — we will suggest features, a timeline and a quote.', 'Hi DataZync, I want to build a mobile app.')
    body += tail()
    write(path, body)

def build_hotel_software():
    path = 'hotel-management-software.html'
    title = 'Hotel Management Software & Room Booking App for Hotels, Resorts & Homestays | DataZync'
    desc = ('DataZync hotel management software and room booking app for hotels, resorts, cottages and homestays in Ooty, Kodaikanal, Yercaud, '
            'Valparai, Coimbatore and across South India — front desk, booking engine, GST billing, housekeeping, restaurant POS and channel manager.')
    faqs = [
        ('What is hotel management software (PMS)?',
         'A property management system runs your hotel day to day: room calendar, reservations, check-in and check-out, guest records, billing, '
         'housekeeping and reports. DataZync builds it around how your property actually works.'),
        ('Is there a room booking app for guests?',
         'Yes. Guests can see available rooms, choose dates, pay online and receive confirmation on WhatsApp. Owners get a separate app to view bookings, occupancy and payments.'),
        ('Can it connect to Booking.com, Airbnb, Agoda and MakeMyTrip?',
         'Yes, through a channel manager integration, so availability updates everywhere and double bookings are avoided.'),
        ('Does it generate GST invoices?',
         'Yes. Room, food and service bills are generated with GST, and you can download daily, monthly and tax reports.'),
        ('Is it suitable for a small homestay?',
         'Yes. Small properties can start with booking, billing and the owner app, and add restaurant, housekeeping or multi-property features later.'),
        ('Can I manage more than one property?',
         'Yes. Multi-property groups get a single login with property-wise reports and a combined dashboard.'),
    ]
    areas = ['Ooty', 'Coonoor', 'Kotagiri', 'Kodaikanal', 'Yercaud', 'Valparai', 'Coimbatore', 'Erode', 'Salem', 'Munnar', 'Coorg', 'Wayanad', 'South India']
    schema = {'@context': 'https://schema.org', '@graph': [
        webpage_schema(path, title, desc),
        breadcrumb_schema([('Home', ''), ('Hotel Management Software', path)]),
        {'@type': 'SoftwareApplication', '@id': SITE + path + '#software', 'name': 'DataZync Hotel Management Software',
         'applicationCategory': 'BusinessApplication', 'applicationSubCategory': 'Hotel property management system',
         'operatingSystem': 'Web, Android, iOS', 'description': desc, 'publisher': ORG_REF, 'url': SITE + path,
         'featureList': ['Room booking engine', 'Room booking app for guests', 'Owner mobile app', 'Front desk & check-in',
                         'GST billing', 'Housekeeping', 'Restaurant POS & KOT', 'Channel manager & OTA sync', 'WhatsApp notifications', 'Reports'],
         'offers': {'@type': 'Offer', 'priceCurrency': 'INR', 'availability': 'https://schema.org/InStock', 'url': SITE + 'index.html#contact'}},
        service_schema('Hotel Management Software & Room Booking App Development', desc, path, areas,
                       'Hotel software development',
                       ['Hotel management software (PMS)', 'Room booking app', 'Online booking engine', 'Channel manager integration',
                        'Restaurant POS', 'Housekeeping app']),
        faq_schema(faqs)]}
    body = head(title, desc, path, schema,
                'hotel management software, hotel software Coimbatore, room booking app, hotel booking app, resort management software, '
                'homestay booking software, PMS India, hotel software Ooty, hotel software Kodaikanal, hotel billing software GST, DataZync')
    body += nav('hotelsw')
    body += crumbs_html([('Home', 'index.html'), ('Hotel Management Software', None)])
    body += hero('PMS · Booking engine · Room booking app',
                 'Hotel management software &amp; <span class="highlight">room booking app</span>',
                 'Run bookings, check-ins, billing, housekeeping and your restaurant from one system — on desktop and mobile. '
                 'Built by DataZync for <strong>hotels, resorts, cottages and homestays</strong> in Ooty, Kodaikanal, Yercaud, Valparai and across South India.',
                 ['Room calendar & booking engine', 'GST billing', 'Owner & guest apps', 'OTA channel sync'],
                 'Hi DataZync, I want a demo of the hotel management software / room booking app.')
    body += section('Features', 'Everything your front desk needs', cards([
        ('📅', 'Room calendar & reservations', 'Drag-and-drop calendar, room types, rates, seasons, blocks and group bookings.'),
        ('🧾', 'Front desk & GST billing', 'Check-in/out, ID capture, advances, folios and GST invoices in seconds.'),
        ('🧹', 'Housekeeping', 'Room status (clean, dirty, inspected), tasks and staff assignment from a phone.'),
        ('🍽️', 'Restaurant POS & KOT', 'Table orders, kitchen tickets and room-charge posting.'),
        ('🔄', 'Channel manager', 'Two-way sync with Booking.com, Airbnb, Agoda, MakeMyTrip and Goibibo.'),
        ('🌐', 'Website booking engine', 'Direct bookings from your own website with UPI and card payments.'),
        ('💬', 'WhatsApp automation', 'Booking confirmations, directions, check-in reminders and feedback requests.'),
        ('📊', 'Reports', 'Occupancy, ADR, revenue, collections, GST and staff reports.'),
        ('🏢', 'Multi-property', 'Manage several properties with one login and combined dashboards.'),
    ]), alt=True)
    body += section('Room booking app', 'Room booking app for guests — and an app for owners', cards([
        ('📱', 'Guest booking app', 'Browse rooms, check availability, choose dates and pay online. Confirmation arrives on WhatsApp.',
         ['Real-time availability', 'UPI, card & wallet payments', 'Booking history & invoices']),
        ('👤', 'Owner & manager app', 'See today’s arrivals, departures, occupancy and collections from anywhere.',
         ['Instant booking alerts', 'Block or open rooms', 'Daily revenue summary']),
        ('🛎️', 'Staff app', 'Housekeeping and front-desk tasks on the phone, with photos and status updates.',
         ['Room status updates', 'Task assignment', 'Maintenance requests']),
    ]), sid='booking-app')
    body += section('Who it is for', 'Built for South Indian hospitality', chips([
        ('Hotels', None), ('Resorts', None), ('Cottages', None), ('Homestays', None), ('Villas', None), ('Tea-estate bungalows', None),
        ('Lodges', None), ('Service apartments', None), ('Hostels', None), ('Multi-property groups', None)]), alt=True)
    body += section('Locations', 'Hotel software &amp; booking apps for', chips(
        [(l, hill_url(h)) for h, l in HILL_PAGES] + [('Munnar', 'hospitality-website-booking.html#destinations'), ('Coorg', 'hospitality-website-booking.html#destinations'),
         ('Wayanad', 'hospitality-website-booking.html#destinations')] + [(l, city_url(s)) for s, l in CITY_PAGES]))
    body += section('Clients', 'Hospitality brands that trust DataZync', clients_html(HOSPITALITY_CLIENTS), alt=True)
    body += faq_html(faqs)
    body += cta('See it working for your property', 'Ask for a free demo on WhatsApp — tell us your number of rooms and what you use today.',
                'Hi DataZync, please share a demo of the hotel management software and room booking app.')
    body += tail()
    write(path, body)

# ───────────────────────── sitemap & robots ─────────────────────────
def build_sitemap():
    pages = [('', '1.0', 'weekly'), ('about.html', '0.8', 'monthly'), ('hospitality-website-booking.html', '0.9', 'monthly'),
             ('digital-marketing-agency.html', '0.9', 'monthly'), ('areas-we-serve.html', '0.8', 'monthly')]
    pages += [(p, '0.9', 'monthly') for p, _ in SERVICE_PAGES]
    pages += [(city_url(s), '0.8', 'monthly') for s, _ in CITY_PAGES]
    pages += [(hill_url(h), '0.8', 'monthly') for h, _ in HILL_PAGES]
    pages += [('deliver.html', '0.6', 'monthly'), ('team.html', '0.6', 'monthly'), ('careers.html', '0.6', 'weekly')]
    urls = ''.join(f'  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>{f}</changefreq>\n    <priority>{pr}</priority>\n  </url>\n'
                   for p, pr, f in pages)
    write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
    write('robots.txt', f'User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}sitemap.xml\n')

if __name__ == '__main__':
    build_hospitality()
    build_marketing()
    build_areas()
    for s, _ in CITY_PAGES: build_city(s)
    for h, _ in HILL_PAGES: build_hill(h)
    build_mobile_app()
    build_hotel_software()
    build_sitemap()
