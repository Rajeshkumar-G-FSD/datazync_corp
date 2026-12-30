"""Updates footer links on the hand-written pages (index, about, careers, team, deliver). Safe to re-run."""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
COMPANY = '''        <a href="about.html">About Us</a>
        <a href="team.html">Our Team</a>
        <a href="careers.html">Careers</a>
        <a href="deliver.html">How We Deliver</a>
        <a href="areas-we-serve.html">Areas We Serve</a>'''
SERVICES = '''        <a href="web-development-company-coimbatore.html">Website Development</a>
        <a href="mobile-app-development.html">Mobile App Development</a>
        <a href="hotel-management-software.html">Hotel Management Software</a>
        <a href="hotel-management-software.html#booking-app">Room Booking App</a>
        <a href="hospitality-website-booking.html">Hotel &amp; Resort Booking Websites</a>
        <a href="digital-marketing-agency.html">Digital Marketing</a>
        <a href="digital-marketing-agency.html#ads">Meta &amp; Google Ads</a>'''
def contact(email): return f'''        <a href="https://wa.me/917806897800" target="_blank" rel="noopener">WhatsApp +91 780 689 7800</a>
        <a href="tel:+917806897800">Call +91 780 689 7800</a>
        <a href="mailto:{email}">{email}</a>
        <a href="index.html#contact">Book a Free Call</a>'''
AREAS = '''    <div class="footer-areas">
      <span>Areas we serve:</span>
      <a href="web-development-company-coimbatore.html">Coimbatore</a> <a href="web-development-company-erode.html">Erode</a> <a href="web-development-company-salem.html">Salem</a> <a href="web-development-company-chennai.html">Chennai</a> <a href="web-development-company-bengaluru.html">Bengaluru</a> <a href="web-development-company-kochi.html">Kochi</a> <a href="web-development-company-hyderabad.html">Hyderabad</a> <a href="web-development-company-madurai.html">Madurai</a>
      <a href="hotel-booking-website-ooty-nilgiris.html">Ooty &amp; Nilgiris</a>
      <a href="hotel-booking-website-kodaikanal.html">Kodaikanal</a>
      <a href="hotel-booking-website-yercaud.html">Yercaud</a>
      <a href="hotel-booking-website-valparai.html">Valparai</a>
      <a href="areas-we-serve.html">All South India →</a>
    </div>
'''
BOTTOM_LINKS = '''      <div class="footer-links">
        <a href="areas-we-serve.html">Areas We Serve</a>
        <a href="index.html#contact">Contact</a>
      </div>'''

def col(s, title, body):
    pat = re.compile(r'(<h4>' + re.escape(title) + r'</h4>\n)(.*?)(\n      </div>)', re.S)
    s, n = pat.subn(lambda m: m.group(1) + body + m.group(3), s, count=1)
    assert n == 1, title
    return s

for f in ['index.html', 'about.html', 'careers.html', 'team.html']:
    p = os.path.join(ROOT, f); s = open(p, encoding='utf-8').read()
    email = re.search(r'<h4>Contact</h4>.*?mailto:([^"]+)"', s, re.S).group(1)
    s = col(s, 'Company', COMPANY); s = col(s, 'Services', SERVICES); s = col(s, 'Contact', contact(email))
    s = re.sub(r'      <div class="footer-links">\n.*?\n      </div>', BOTTOM_LINKS, s, count=1, flags=re.S)
    s = s.replace('<p class="footer-tagline">Smart Thinking. Digital Execution.</p>',
                  '<p class="footer-tagline">DataZync — software, website, hospitality booking and digital marketing company in Coimbatore, serving all of South India.</p>')
    if 'class="footer-areas"' in s:
        s = re.sub(r'    <div class="footer-areas">\n.*?\n    </div>\n', lambda m: AREAS, s, count=1, flags=re.S)
    else:
        s = s.replace('    <div class="footer-bottom">', AREAS + '    <div class="footer-bottom">', 1)
    s = s.replace('<p>© 2025 DataZync. All rights reserved.</p>', '<p>© 2026 DataZync. All rights reserved. Coimbatore · Erode · South India</p>')
    open(p, 'w', encoding='utf-8').write(s); print('patched', f)

p = os.path.join(ROOT, 'deliver.html'); s = open(p, encoding='utf-8').read()
if 'footer-seo-links' not in s:
    s = s.replace('    <span class="footer-copy">Smart Thinking. Digital Execution.</span>\n  </footer>',
        '    <span class="footer-copy">Smart Thinking. Digital Execution.</span>\n'
        '    <div class="footer-seo-links"><a href="index.html#services">Services</a> · <a href="hospitality-website-booking.html">Hospitality Websites</a> · '
        '<a href="mobile-app-development.html">Mobile Apps</a> · <a href="hotel-management-software.html">Hotel Software</a> · '
        '<a href="digital-marketing-agency.html">Digital Marketing</a> · <a href="areas-we-serve.html">Areas We Serve</a> · <a href="index.html#contact">Contact</a></div>\n  </footer>', 1)
    assert 'footer-seo-links' in s
    s = s.replace('© 2025 DataZync', '© 2026 DataZync')
    open(p, 'w', encoding='utf-8').write(s); print('patched deliver.html')
