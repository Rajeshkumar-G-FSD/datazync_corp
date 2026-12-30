"""Rewrites index.html's SEO head (title, meta, Open Graph, JSON-LD). Run: python3 tools/seo/homepage_head.py"""
import json, os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
P = os.path.join(ROOT, 'index.html')
s = open(P, encoding='utf-8').read()

TITLE = 'DataZync | Website, Mobile App, Hotel Software & Digital Marketing Company in Coimbatore'
DESC = ('DataZync builds websites, mobile apps, hotel management software and room booking apps, and runs digital marketing (Meta & Google Ads, '
        'SEO, reels, cinematic video) for Coimbatore, Erode, Salem, the Nilgiris, Ooty, Yercaud, Kodaikanal, Valparai and all of South India.')
KW = ('DataZync, Data Zync, datazync.com, website development Coimbatore, mobile app development Coimbatore, hotel management software, '
      'room booking app, room booking software, digital marketing Coimbatore, digital marketing Erode, digital marketing Salem, '
      'website design Erode, website design Salem, hotel booking website Ooty, Nilgiris, Yercaud resort website, Kodaikanal, Valparai, '
      'software company Coimbatore, web development company Coimbatore, website design Coimbatore, '
      'app development company Coimbatore, digital marketing agency Coimbatore, software company Chennai, web development Bengaluru, '
      'website design Kochi, software company South India, resort booking website Ooty, hotel website Kodaikanal, homestay website Munnar, '
      'Meta ads agency, Google ads agency, lead generation, cinematic video production, Instagram reels, SEO company Coimbatore, Erode')
S = 'https://datazync.com/'
CITIES = ['Coimbatore', 'Erode', 'Salem', 'Nilgiris', 'Ooty', 'Coonoor', 'Kotagiri', 'Yercaud', 'Valparai', 'Pollachi', 'Namakkal', 'Chennai', 'Bengaluru', 'Kochi', 'Hyderabad', 'Madurai', 'Tiruppur', 'Salem', 'Trichy', 'Tirunelveli',
          'Mysuru', 'Mangaluru', 'Thiruvananthapuram', 'Kozhikode', 'Thrissur', 'Visakhapatnam', 'Vijayawada', 'Pondicherry',
          'Kodaikanal', 'Munnar', 'Coorg', 'Wayanad']
SERVICES = [
    ('Website Design & Development', S + 'web-development-company-coimbatore.html'),
    ('Custom Software & ERP Development', S + '#services'),
    ('Mobile App Development', S + 'mobile-app-development.html'),
    ('Hotel Management Software', S + 'hotel-management-software.html'),
    ('Room Booking App', S + 'hotel-management-software.html#booking-app'),
    ('AI & Business Automation', S + '#services'),
    ('E-commerce Website Development', S + '#services'),
    ('Hotel, Resort & Homestay Booking Websites', S + 'hospitality-website-booking.html'),
    ('Digital Marketing', S + 'digital-marketing-agency.html'),
    ('Meta Ads (Facebook & Instagram)', S + 'digital-marketing-agency.html#ads'),
    ('Google Ads', S + 'digital-marketing-agency.html#ads'),
    ('Lead Generation', S + 'digital-marketing-agency.html#ads'),
    ('SEO & Google Business Profile', S + 'digital-marketing-agency.html#seo'),
    ('Cinematic Video Production', S + 'digital-marketing-agency.html#video'),
    ('Instagram Reels & Short Videos', S + 'digital-marketing-agency.html#video'),
    ('Social Media Management', S + 'digital-marketing-agency.html#seo'),
    ('UI/UX & Brand Design', S + '#services'),
]
addr = lambda street, city, pin: {'@type': 'PostalAddress', 'streetAddress': street, 'addressLocality': city,
                                  'addressRegion': 'Tamil Nadu', 'postalCode': pin, 'addressCountry': 'IN'}
org = {
    '@type': ['Organization', 'ProfessionalService'], '@id': S + '#organization',
    'name': 'DataZync', 'alternateName': ['Data Zync', 'DataZync Technologies', 'datazync.com'],
    'url': S, 'logo': {'@type': 'ImageObject', 'url': S + 'public/images/datazync-logo-full.jpg', 'width': 512, 'height': 512},
    'image': S + 'public/images/datazync-logo-full.jpg',
    'description': ('DataZync is a software, website and app development company and digital marketing agency headquartered in '
                    'Coimbatore, Tamil Nadu, serving businesses across South India.'),
    'slogan': 'Smart Thinking. Digital Execution.',
    'telephone': '+917806897800', 'email': 'hello@datazync.com', 'priceRange': '₹₹',
    'foundingDate': '2023', 'founder': {'@type': 'Person', 'name': 'Rajeshkumar'},
    'address': addr('No.7, Srisendur Guru Prasad Avenue, Karamadai Main Road, Kovil Palayam, SS Kulam', 'Coimbatore', '641107'),
    'location': [
        {'@type': 'Place', 'name': 'DataZync Coimbatore', 'address': addr('No.7, Srisendur Guru Prasad Avenue, Karamadai Main Road, Kovil Palayam, SS Kulam', 'Coimbatore', '641107')},
        {'@type': 'Place', 'name': 'DataZync Erode', 'address': addr('No.2/1, 7th Cross, Kumaran Nagar, Rangampalayam', 'Erode', '638009')}],
    'geo': {'@type': 'GeoCoordinates', 'latitude': 11.0168, 'longitude': 76.9558},
    'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
        'dayOfWeek': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'], 'opens': '09:30', 'closes': '18:30'}],
    'contactPoint': [{'@type': 'ContactPoint', 'telephone': '+917806897800', 'contactType': 'sales',
                      'areaServed': 'IN', 'availableLanguage': ['English', 'Tamil']}],
    'areaServed': [{'@type': 'AdministrativeArea', 'name': n} for n in ['South India', 'Tamil Nadu', 'Kerala', 'Karnataka', 'Telangana', 'Andhra Pradesh', 'Puducherry']]
                  + [{'@type': 'City', 'name': c} for c in CITIES],
    'knowsAbout': ['Software development', 'Web development', 'Mobile app development', 'Hotel booking engines', 'Digital marketing',
                   'Meta Ads', 'Google Ads', 'Search engine optimisation', 'Video production', 'AI automation'],
    'sameAs': ['https://www.instagram.com/worldofrajeshkumar/', 'https://www.facebook.com/grajeshkumar88',
               'https://www.linkedin.com/in/rajeshkumargandroid/'],
    'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'DataZync Services', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'url': u}} for n, u in SERVICES]},
}
faq = [
    ('What is DataZync?', 'DataZync (datazync.com) is a software, website and app development company and digital marketing agency headquartered in Coimbatore, Tamil Nadu, with an office in Erode, serving businesses across South India.'),
    ('What services does DataZync offer?', 'Website design and development, mobile app development, hotel management software, room booking apps, custom software and ERP, AI automation, e-commerce, hotel and resort booking websites, Meta and Google Ads, lead generation, SEO, cinematic video production, reels and social media management.'),
    ('Where is DataZync located?', 'DataZync has an office in Coimbatore (Karamadai Main Road, SS Kulam, Tamil Nadu 641107) and an office in Erode (Rangampalayam, Tamil Nadu 638009).'),
    ('Which cities does DataZync serve?', 'Coimbatore, Erode, Salem, the Nilgiris (Ooty, Coonoor, Kotagiri), Yercaud, Kodaikanal, Valparai, Chennai, Bengaluru, Kochi, Hyderabad, Madurai, Tiruppur, Trichy, Mysuru, Mangaluru, Thiruvananthapuram, Visakhapatnam, Pondicherry and the rest of South India, plus Munnar, Coorg and Wayanad.'),
    ('Does DataZync build booking websites for resorts in Ooty, Kodaikanal and Munnar?', 'Yes. DataZync builds direct-booking websites with availability calendars, UPI and card payments, WhatsApp booking alerts and OTA sync for hotels, resorts, cottages and homestays.'),
    ('How long does it take to build a website with DataZync?', 'A standard business website typically takes 2–4 weeks. Web applications, booking engines or e-commerce stores usually take 4–10 weeks. We share a clear timeline before starting.'),
    ('How do I get started with DataZync?', 'Fill out the free consultation form on datazync.com or WhatsApp +91 780 689 7800. We usually reply the same working day.'),
]
graph = [org,
         {'@type': 'WebSite', '@id': S + '#website', 'url': S, 'name': 'DataZync', 'alternateName': 'Data Zync',
          'inLanguage': 'en-IN', 'publisher': {'@id': S + '#organization'}},
         {'@type': 'WebPage', '@id': S + '#webpage', 'url': S, 'name': TITLE, 'description': DESC, 'inLanguage': 'en-IN',
          'isPartOf': {'@id': S + '#website'}, 'about': {'@id': S + '#organization'}},
         {'@type': 'FAQPage', '@id': S + '#faq', 'mainEntity': [
             {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}]

head = f'''<html lang="en-IN">
<head>
  <meta charset="UTF-8">
  <link rel="icon" type="image/png" sizes="48x48" href="public/images/datazync-favicon.png">
  <link rel="icon" type="image/png" sizes="96x96" href="public/images/datazync-favicon.png">
  <link rel="shortcut icon" href="public/images/datazync-favicon.png">
  <link rel="apple-touch-icon" sizes="180x180" href="public/images/datazync-apple-touch.png">
  <meta name="theme-color" content="#080810">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{TITLE}</title>
  <meta name="description" content="{DESC}">
  <meta name="keywords" content="{KW}">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <meta name="author" content="DataZync">
  <meta name="geo.region" content="IN-TN">
  <meta name="geo.placename" content="Coimbatore">
  <meta name="geo.position" content="11.0168;76.9558">
  <meta name="ICBM" content="11.0168, 76.9558">
  <link rel="canonical" href="{S}">
  <link rel="alternate" hreflang="en-IN" href="{S}">
  <link rel="alternate" hreflang="x-default" href="{S}">
  <!-- Paste the Google Search Console / Bing verification tags here when you set them up:
  <meta name="google-site-verification" content="YOUR-CODE">
  <meta name="msvalidate.01" content="YOUR-CODE"> -->

  <!-- Open Graph -->
  <meta property="og:type" content="website">
  <meta property="og:url" content="{S}">
  <meta property="og:title" content="{TITLE}">
  <meta property="og:description" content="{DESC}">
  <meta property="og:image" content="{S}public/images/datazync-logo-full.jpg">
  <meta property="og:image:alt" content="DataZync logo">
  <meta property="og:site_name" content="DataZync">
  <meta property="og:locale" content="en_IN">

  <!-- Twitter Card -->
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{TITLE}">
  <meta name="twitter:description" content="{DESC}">
  <meta name="twitter:image" content="{S}public/images/datazync-logo-full.jpg">

  <!-- Schema: Organization + ProfessionalService, WebSite, WebPage, FAQ -->
  <script type="application/ld+json">
{json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2)}
  </script>'''

start = s.index('<html')
m = re.search(r'<script type="application/ld\+json">.*?</script>', s, re.S)
s = s[:start] + head + s[m.end():]
open(P, 'w', encoding='utf-8').write(s)
print('index.html head updated')
