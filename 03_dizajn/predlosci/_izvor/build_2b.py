"""F3 sinteza, dio 2b: servisni i okvirni predlošci (T10–T17).
Pokretanje (iz bilo kojeg direktorija):  python3 -I build_2b.py
Koristi zajedničke dijelove iz build.py (ne mijenja ga): zaglavlje, podnožje, ikone, <head>.
Dodaje samo ono što build.py nema: EN zaglavlje i podnožje (T16, lang="en"; HR i EN se ne miješaju na istoj stranici).
F3 integracija: poveznice zaglavlja i podnožja, dodaci CSS/JS i obrada filtara/ćelija su u build.py i design systemu.
Izlaz: ../<naziv>.html. Mijenja se izvor (*.tpl.html, ovaj skript), ne gotov HTML."""
import os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
import build as B  # noqa: E402  (build.py nema popratnih učinaka pri uvozu)

OUT = B.OUT
I = B.I
P, DS = '', '../design-system/'
EXTRA_CSS = ''


def hr_header(cur, util_cur=''):
    return B.header(cur, P, DS, util_cur)


def hr_footer():
    return B.footer(DS, P)


def en_head(title, desc):
    return B.head(title, desc, DS, EXTRA_CSS)


def en_header():
    # Prototip: About, Expertise, Team i Tools su odjeljci predloška en-o-nama.html; Projects i News odjeljci EN naslovnice
    # (EN popis projekata i EN vijesti nisu zasebni predlošci; u produkciji /en/projects/ i /en/news/).
    items = [('en-o-nama.html', 'About us'), ('en-o-nama.html#expertise', 'Expertise'), ('en-naslovnica.html#projects', 'Projects'),
             ('en-o-nama.html#tools', 'Tools'), ('en-o-nama.html#team', 'Team'), ('en-naslovnica.html#news', 'News')]
    nav = ''.join(f'<li class="nav__item"><a class="nav__link" href="{h}">{t}</a></li>' for h, t in items)
    mnav = ''.join(f'<li><a href="{h}">{t} {I["ARR"]}</a></li>' for h, t in items)
    return f'''<div class="cookie" id="cookie" role="region" aria-labelledby="cookie-h" hidden>
  <div class="wrap cookie__grid">
    <div><h2 id="cookie-h">Cookies on this website</h2>
      <p>Necessary cookies make the website work. We use analytics cookies only if you accept them. <a href="{B.LIVE['kolacici']}" hreflang="hr">Cookie policy (in Croatian)</a></p></div>
    <div class="cookie__act">
      <button class="btn btn--secondary" type="button" data-cookie="prihvati">Accept analytics</button>
      <button class="btn btn--secondary" type="button" data-cookie="odbij">Reject analytics</button>
    </div>
  </div>
</div>
<a class="skip" href="#sadrzaj">Skip to content</a>
<div class="util">
  <div class="wrap">
    <p>Public non-profit agency of the cities of Koprivnica, Varaždin and Virovitica</p>
    <nav aria-label="Utility menu">
      <ul>
        <li><a href="#contact">Contact</a></li>
        <li><a class="lang" href="naslovnica.html" lang="hr" hreflang="hr"><span aria-hidden="true">HR</span><span class="vh">Hrvatski</span></a></li>
      </ul>
    </nav>
  </div>
</div>
<header class="site-head">
  <div class="wrap head-row">
    <a class="logo" href="en-naslovnica.html"><img src="{DS}assets/logo-color.svg" width="196" height="70" alt="Regionalna energetska agencija Sjever (REA North), home"></a>
    <nav class="nav" aria-label="Main menu">
      <div class="nav__group"><ul>{nav}</ul></div>
    </nav>
    <div class="m-actions">
      <a class="icon-btn" href="tel:+38548289245">{I["PHONE"]}Call</a>
      <a class="icon-btn" href="#contact">{I["INFO"]}Contact</a>
      <button class="icon-btn" type="button" id="mnav-btn" aria-expanded="false" aria-controls="mnav">{I["MENU"]}Menu</button>
    </div>
  </div>
  <nav class="mnav" id="mnav" aria-label="Main menu (mobile)" data-open="false">
    <div class="wrap">
      <ul>{mnav}</ul>
      <p class="mnav__util"><a href="#contact">Contact</a><a href="naslovnica.html" lang="hr" hreflang="hr">Hrvatski</a></p>
    </div>
  </nav>
</header>'''


def en_footer():
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot__grid">
      <div>
        <img class="foot__logo" src="{DS}assets/logo-white.svg" width="210" height="75" alt="Regionalna energetska agencija Sjever (REA North)">
        <p>Public non-profit institution. Founders: City of Koprivnica, City of Varaždin and City of Virovitica.</p>
        <p class="meta" style="margin-top:12px;color:var(--c-blue-100t)">Memberships: <span class="ph">[to be confirmed]</span></p>
      </div>
      <div>
        <h2>Contact</h2>
        <ul>
          <li><a href="tel:+38548289245">+385 48 289 245</a></li>
          <li><a href="mailto:info@rea-sjever.hr">info@rea-sjever.hr</a></li>
          <li>Trg dr. Žarka Dolinara 1, Koprivnica, Croatia</li>
          <li>Trg bana Josipa Jelačića 17, Varaždin, Croatia</li>
        </ul>
      </div>
      <div>
        <h2>For partners</h2>
        <ul>
          <li><a href="en-naslovnica.html#projects">Projects</a></li>
          <li><a href="en-o-nama.html#team">Team</a></li>
          <li><a href="en-naslovnica.html#news">News</a></li>
        </ul>
      </div>
      <div>
        <h2>Website</h2>
        <ul>
          <li><a href="izjava-o-pristupacnosti.html" hreflang="hr">Accessibility statement (in Croatian)</a></li>
          <li><a href="{B.LIVE['gdpr']}" hreflang="hr">Privacy and cookies (in Croatian)</a></li>
          <li><button class="foot__linkbtn" type="button" data-cookie-open>Cookie settings</button></li>
          <li><a href="naslovnica.html" lang="hr" hreflang="hr">Hrvatski</a></li>
        </ul>
      </div>
    </div>
    <div class="foot__bottom">
      <p>© 2026 Regionalna energetska agencija Sjever</p>
      <p><a href="{B.LIVE['li']}">LinkedIn</a> · <a href="{B.LIVE['fb']}">Facebook</a> · <a href="{B.LIVE['yt']}">YouTube</a></p>
    </div>
  </div>
</footer>'''


def build(tpl, out_name, cur='', util_cur='', lang='hr', variant=None):
    s = B.rd(os.path.join(D, tpl))
    # Varijante iz istog izvora: <!--V:ime--> … <!--/V:ime-->
    def keep(m):
        return m.group(2) if m.group(1) == variant else ''
    s = re.sub(r'<!--V:(\w+)-->(.*?)<!--/V:\1-->', keep, s, flags=re.S)
    if lang == 'en':
        s = re.sub(r'\{\{HEAD\|(.*?)\|(.*?)\}\}', lambda m: en_head(m.group(1), m.group(2)), s)
        rep = {'{{HEADER}}': en_header(), '{{FOOTER}}': en_footer()}
    else:
        s = re.sub(r'\{\{HEAD\|(.*?)\|(.*?)\}\}', lambda m: B.head(m.group(1), m.group(2), DS, EXTRA_CSS), s)
        rep = {'{{HEADER}}': hr_header(cur, util_cur), '{{FOOTER}}': hr_footer()}
    rep.update({'{{DS}}': DS, '{{P}}': P, '{{JS}}': f'<script src="{DS}komponente.js" defer></script>'})
    for k, v in rep.items():
        s = s.replace(k, v)
    s = re.sub(r'\{\{I:(\w+)\}\}', lambda m: I[m.group(1)], s)
    s = B.finish(s)
    left = re.findall(r'\{\{[^}]+\}\}', s)
    assert not left, left
    out_path = os.path.join(OUT, out_name)
    open(out_path, 'w', encoding='utf-8').write(s)
    print(out_name, round(len(s.encode()) / 1024, 1), 'KB')


if __name__ == '__main__':
    build('dokumenti.tpl.html', 'dokumenti.html', 'oag+')
    build('kontakt.tpl.html', 'kontakt.html', '', 'kontakt')
    build('alati.tpl.html', 'alati.html', 'zna+')
    build('alat-pitai.tpl.html', 'alat-pitai.html', 'zna+')
    build('javni-pozivi.tpl.html', 'javni-pozivi.html', 'gra+')
    build('pretraga.tpl.html', 'pretraga.html', '', 'pretraga', variant='rezultati')
    build('pretraga.tpl.html', 'pretraga-prazno.html', '', 'pretraga', variant='prazno')
    build('404.tpl.html', '404.html')
    # en-naslovnica.html gradi build_i1.py (tablica projekata iz istog izvora kao HR, I1-A3a)
    build('izjava-o-pristupacnosti.tpl.html', 'izjava-o-pristupacnosti.html')
