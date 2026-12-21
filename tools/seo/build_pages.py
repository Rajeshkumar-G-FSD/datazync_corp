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
    ('kochi', 'Kochi'), ('hyderabad', 'Hyderabad'), ('madurai', 'Madurai'), ('erode', 'Erode'),
]
def city_url(c): return f'web-development-company-{c}.html'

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
        <a href="index.html#services">Software &amp; App Development</a>
        <a href="web-development-company-coimbatore.html">Website Development</a>
        <a href="hospitality-website-booking.html">Hotel &amp; Resort Booking Websites</a>
        <a href="digital-marketing-agency.html">Digital Marketing</a>
        <a href="digital-marketing-agency.html#ads">Meta &amp; Google Ads</a>
        <a href="digital-marketing-agency.html#video">Cinematic Video &amp; Reels</a>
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
      <a href="hospitality-website-booking.html#destinations">Ooty</a>
      <a href="hospitality-website-booking.html#destinations">Kodaikanal</a>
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
    dest_html = ''.join(
        f'<div class="card"><h3>{esc(s)}</h3><p>{esc(", ".join(ds))}</p></div>' for s, ds in by_state.items())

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
                       ['Coimbatore', 'Chennai', 'Bengaluru', 'Kochi', 'Hyderabad', 'Madurai', 'Erode', 'Tiruppur', 'Salem', 'South India'],
                       'Digital marketing', [s for s, _ in services] + ['Landing page design', 'Conversion tracking & analytics']),
        faq_schema(faqs)]}
    body = head(title, desc, path, schema,
                'digital marketing agency Coimbatore, Meta ads agency, Facebook ads Coimbatore, Google ads agency Chennai, lead generation company South India, '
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
    body += section('Locations', 'Digital marketing across South India', chips(
        [(f'Digital marketing {l}', city_url(c)) for c, l in CITY_PAGES] + [('All areas we serve', 'areas-we-serve.html')]))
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
              'Mobile app development', 'AI & automation', 'Meta Ads', 'Google Ads', 'Lead generation', 'SEO', 'Cinematic video & reels',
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
    kw = (f'software company in {n}, web development company {n}, website design {n}, app development {n}, digital marketing agency {n}, '
          f'Meta ads {n}, Google ads {n}, SEO company {n}, DataZync {n}')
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
    body += section('Industries', f'Industries we serve in {n}', chips([(i, None) for i in c['industries']]))
    body += section('Coverage', f'Areas we cover in and around {n}', chips([(a, None) for a in c['nearby']]), alt=True)
    t, txt = c['extra']
    body += section('Also', t, f'<div class="prose"><p>{txt}</p></div>')
    if c['office']:
        a = OFFICES[slug]
        body += section('Visit us', f'Our {n} office',
                        f'<div class="card" style="max-width:640px"><h3>DataZync — {n}</h3><p>{esc(a["streetAddress"])}, {esc(a["addressLocality"])}, Tamil Nadu {a["postalCode"]}</p>'
                        f'<p style="margin-top:10px">Mon–Sat · WhatsApp / call <a href="tel:+{WA}">{PHONE_DISPLAY}</a> before visiting.</p></div>', alt=True)
    others = [(f'{l}', city_url(s)) for s, l in CITY_PAGES if s != slug]
    body += section('Nearby', 'We also work with businesses in', chips(others + [('All South India', 'areas-we-serve.html')]))
    body += faq_html(faqs, f'Questions from {n} businesses')
    body += cta(f'Start your project in {n}', 'Tell us what you need — website, software, app or marketing — and get a free consultation on WhatsApp.',
                f'Hi DataZync, I am from {n}. I need help with a website/software/marketing project.')
    body += tail()
    write(path, body)

# ───────────────────────── Areas hub ─────────────────────────
REGIONS = [
    ('Tamil Nadu', ['Coimbatore', 'Chennai', 'Madurai', 'Erode', 'Tiruppur', 'Salem', 'Trichy (Tiruchirappalli)', 'Tirunelveli', 'Thoothukudi',
                    'Vellore', 'Hosur', 'Karur', 'Namakkal', 'Dindigul', 'Thanjavur', 'Kanchipuram', 'Nagercoil', 'Pollachi', 'Ooty', 'Kodaikanal']),
    ('Kerala', ['Kochi', 'Thiruvananthapuram', 'Kozhikode', 'Thrissur', 'Palakkad', 'Kottayam', 'Kollam', 'Kannur', 'Malappuram', 'Alappuzha', 'Munnar', 'Wayanad']),
    ('Karnataka', ['Bengaluru', 'Mysuru', 'Mangaluru', 'Hubballi–Dharwad', 'Belagavi', 'Udupi', 'Shivamogga', 'Coorg (Madikeri)', 'Chikmagalur']),
    ('Telangana & Andhra Pradesh', ['Hyderabad', 'Warangal', 'Visakhapatnam', 'Vijayawada', 'Guntur', 'Tirupati', 'Nellore', 'Kurnool', 'Rajahmundry']),
    ('Puducherry', ['Pondicherry', 'Karaikal']),
]
CITY_LINK = {l: city_url(s) for s, l in CITY_PAGES}
CITY_LINK.update({'Ooty': 'hospitality-website-booking.html#destinations', 'Kodaikanal': 'hospitality-website-booking.html#destinations',
                  'Munnar': 'hospitality-website-booking.html#destinations', 'Wayanad': 'hospitality-website-booking.html#destinations',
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
        for s, l in CITY_PAGES) + '<a class="card" href="hospitality-website-booking.html#destinations"><h3>Hill stations &amp; beaches</h3>'
        '<p>Ooty, Kodaikanal, Munnar, Coorg, Wayanad, Pondicherry and more.</p><span class="more">Hospitality websites →</span></a></div>')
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

# ───────────────────────── sitemap & robots ─────────────────────────
def build_sitemap():
    pages = [('', '1.0', 'weekly'), ('about.html', '0.8', 'monthly'), ('hospitality-website-booking.html', '0.9', 'monthly'),
             ('digital-marketing-agency.html', '0.9', 'monthly'), ('areas-we-serve.html', '0.8', 'monthly')]
    pages += [(city_url(s), '0.8', 'monthly') for s, _ in CITY_PAGES]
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
    build_sitemap()
