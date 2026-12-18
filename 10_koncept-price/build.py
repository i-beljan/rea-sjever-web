"""Koncept v6: priče iz prakse (po uzoru na case studies Commercial Services Group), u stilu prvog koncepta.

Gradi dist/: sve stranice koncepta 08 (naslovnice A i B, usluge, skupine, projekti...) + stranicu
„Priče iz prakse” + jednu stranicu po priči. Sadržaj priča: sadrzaj/<slug>.json (A2).
Fotografije priča preuzimaju se jednom s rea-sjever.hr u img/ (vlasništvo REA Sjever).
Upotreba: python3 build.py [mapa_sa_sadrzajem]
"""
import json, re, sys, shutil, pathlib, urllib.request, io
HERE = pathlib.Path(__file__).resolve().parent
K = HERE.parent / '08_koncept-scrolltide'
sys.path.insert(0, str(K))
import build_podstranice as P            # gradi 08/stranice i daje predložak (page, crumbs, contact...)
from PIL import Image
e = P.e
SAD = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / 'sadrzaj'
DIST = HERE / 'dist'; IMG = HERE / 'img'
stories = [json.loads(f.read_text(encoding='utf-8')) for f in sorted(SAD.glob('*.json'))]
ORDER = [s.strip() for s in (SAD / 'REDOSLIJED.txt').read_text(encoding='utf-8').split()] if (SAD / 'REDOSLIJED.txt').exists() else []
stories.sort(key=lambda s: ORDER.index(s['slug']) if s['slug'] in ORDER else 99)

# ---------- fotografije ----------
def fetch(url, name, w=1600):
    out = IMG / f'{name}.jpg'
    if out.exists(): return out.name
    if url.startswith('file://'): data = pathlib.Path(url[7:]).read_bytes()
    else:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (koncept REA Sjever)'})
        data = urllib.request.urlopen(req, timeout=60).read()
    im = Image.open(io.BytesIO(data)).convert('RGB')
    if im.width > w: im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(out, 'JPEG', quality=80, progressive=True)
    return out.name
for s in stories:
    s['_img'] = fetch(s['slika']['url'], f'prica-{s["slug"]}') if s.get('slika', {}).get('url') else None
    s['_extra'] = [(fetch(x['url'], f'prica-{s["slug"]}-{i+2}'), x.get('alt', '')) for i, x in list(enumerate(s.get('slike_dodatne') or []))[:1] if x.get('url')]

CASE_CSS = r"""<style>
  .case-hero { background: radial-gradient(120% 120% at 80% 30%, #0a2e4c 0%, var(--ink) 60%); color: var(--on-dark); padding: clamp(7.5rem, 12vw, 10rem) 0 clamp(3rem, 6vw, 5rem); }
  .case-hero__grid { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(2rem, 5vw, 5rem); align-items: center; }
  .case-hero .eyebrow { color: var(--green); }
  .case-hero h1 { font-size: clamp(2.2rem, 4.2vw, 4rem); line-height: 1.02; letter-spacing: -0.04em; text-wrap: balance; }
  .case-hero .who { margin: 1.4rem 0 0; color: var(--on-dark-2); max-width: 34rem; }
  .case-hero .who b { color: #fff; font-weight: 600; }
  .case-hero__img { border-radius: 28px; overflow: hidden; aspect-ratio: 4 / 3; position: relative; }
  .case-hero__img img { width: 100%; height: 100%; object-fit: cover; }
  .case-hero__img::after { content: ''; position: absolute; inset: 0; background: linear-gradient(200deg, rgb(2 82 138 / 0) 50%, rgb(2 82 138 / 0.55) 100%); }
  @media (max-width: 900px) { .case-hero__grid { grid-template-columns: 1fr; } .case-hero__img { order: -1; aspect-ratio: 16 / 10; } }
  .case-sec { display: grid; grid-template-columns: minmax(0, 0.42fr) minmax(0, 1fr); gap: clamp(1.5rem, 5vw, 5rem); align-items: start; }
  .case-sec h2 { font-size: clamp(2rem, 3.4vw, 3rem); line-height: 1; }
  .case-sec .sub { margin: 0 0 1.2rem; font-family: var(--mono); font-size: 0.74rem; letter-spacing: 0.14em; text-transform: uppercase; color: var(--blue); }
  .case-sec .prose p { max-width: 44rem; }
  .case-sec ul.ticks { list-style: none; margin: 1.2rem 0 0; padding: 0; max-width: 44rem; }
  .case-sec ul.ticks li { position: relative; padding: 0.75rem 0 0.75rem 2rem; border-top: 1px solid var(--line); }
  .case-sec ul.ticks li::before { content: ''; position: absolute; left: 0; top: 1.15rem; width: 12px; height: 12px; border-radius: 50%; background: var(--green); }
  @media (max-width: 860px) { .case-sec { grid-template-columns: 1fr; } }
  .case-figs { display: grid; grid-template-columns: repeat(auto-fit, minmax(14rem, 1fr)); gap: 1rem; }
  .case-figs div { background: var(--blue); color: #fff; border-radius: 28px; padding: clamp(1.6rem, 3vw, 2.4rem); min-height: 13rem; display: flex; flex-direction: column; justify-content: space-between; gap: 1rem; }
  .case-figs div:nth-child(2) { background: var(--ink); }
  .case-figs b { font-size: clamp(4rem, 9vw, 8rem); line-height: 0.82; letter-spacing: -0.06em; font-weight: 700; color: var(--green); font-variant-numeric: tabular-nums; }
  .case-figs > div > span { font-size: 1.1rem; color: #d7e4ee; max-width: 22rem; }
  .case-photo { border-radius: 28px; overflow: hidden; aspect-ratio: 21 / 9; }
  .case-photo img { width: 100%; height: 115%; object-fit: cover; transform: translateY(var(--py, 0)); will-change: transform; }
  .results { list-style: none; margin: 0; padding: 0; border-top: 1px solid var(--text); }
  .results li { padding: 1.3rem 0; border-bottom: 1px solid var(--line); font-size: clamp(1.1rem, 1.6vw, 1.35rem); line-height: 1.4; letter-spacing: -0.01em; }
  .results b { color: var(--blue); font-weight: 700; }
  .quote { background: var(--paper-2); border-radius: 28px; padding: clamp(2rem, 5vw, 4rem); position: relative; }
  .quote blockquote { margin: 0; font-size: clamp(1.4rem, 2.4vw, 2.1rem); line-height: 1.3; letter-spacing: -0.025em; max-width: 54rem; }
  .quote blockquote::before { content: '„'; display: block; font-size: 5rem; line-height: 0.6; color: var(--green); font-weight: 700; margin-bottom: 0.6rem; }
  .quote figcaption { margin-top: 1.6rem; color: var(--muted); }
  .quote figcaption b { display: block; color: var(--text); font-size: 1.05rem; }
  .quote figcaption a { color: var(--blue); }
  .easy { background: var(--ink); color: #fff; border-radius: 28px; padding: clamp(1.4rem, 3vw, 2.2rem) clamp(1.6rem, 3vw, 2.6rem); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 1rem 2rem; }
  .easy p { margin: 0; font-size: clamp(1.1rem, 1.6vw, 1.35rem); max-width: 44rem; }
  .stories-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(1rem, 2vw, 1.6rem); list-style: none; margin: 0; padding: 0; }
  .stories-grid a { display: flex; flex-direction: column; gap: 0.9rem; text-decoration: none; height: 100%; }
  .stories-grid .im { border-radius: 24px; overflow: hidden; aspect-ratio: 4 / 3; position: relative; }
  .stories-grid .im img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s var(--ease); }
  .stories-grid a:hover .im img { transform: scale(1.05); }
  .stories-grid .fig { position: absolute; left: 0.9rem; bottom: 0.9rem; background: rgb(4 26 44 / 0.85); backdrop-filter: blur(6px); color: #fff; border-radius: 14px; padding: 0.55rem 0.85rem; display: flex; gap: 0.5rem; align-items: baseline; max-width: calc(100% - 1.8rem); }
  .stories-grid .fig b { color: var(--green); font-size: 1.7rem; line-height: 1; letter-spacing: -0.04em; }
  .stories-grid .fig span { font-size: 0.82rem; color: #d7e4ee; }
  .stories-grid .k { font-family: var(--mono); font-size: 0.68rem; letter-spacing: 0.12em; text-transform: uppercase; color: var(--green-ink); }
  .stories-grid h3 { font-size: clamp(1.2rem, 1.7vw, 1.45rem); line-height: 1.15; letter-spacing: -0.025em; color: var(--blue); }
  .stories-grid p { margin: 0; color: var(--muted); font-size: 0.96rem; }
  .stories-grid .go { margin-top: auto; font-weight: 600; color: var(--blue); }
  .stories-grid .go::after { content: ' →'; transition: margin 0.25s; }
  .stories-grid a:hover .go::after { margin-left: 4px; }
  @media (max-width: 1000px) { .stories-grid { grid-template-columns: 1fr 1fr; } }
  @media (max-width: 620px) { .stories-grid { grid-template-columns: 1fr; } }
  .feature { display: grid; grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr); gap: clamp(1.5rem, 4vw, 4rem); align-items: center; text-decoration: none; margin-bottom: clamp(2.5rem, 5vw, 4rem); }
  .feature .im { border-radius: 28px; overflow: hidden; aspect-ratio: 16 / 11; }
  .feature .im img { width: 100%; height: 100%; object-fit: cover; transition: transform 0.8s var(--ease); }
  .feature:hover .im img { transform: scale(1.04); }
  .feature h3 { font-size: clamp(1.7rem, 3vw, 2.6rem); line-height: 1.04; letter-spacing: -0.035em; color: var(--blue); margin-top: 0.6rem; }
  .feature p { color: var(--muted); font-size: 1.05rem; margin: 1rem 0 0; }
  .feature .mini-figs { display: flex; gap: 1.6rem; margin-top: 1.6rem; flex-wrap: wrap; }
  .feature .mini-figs b { display: block; font-size: clamp(2.6rem, 4.5vw, 3.8rem); line-height: 0.9; color: var(--green-ink); letter-spacing: -0.05em; }
  .feature .mini-figs span { color: var(--muted); font-size: 0.9rem; max-width: 12rem; display: block; margin-top: 0.3rem; }
  .feature .go { display: inline-block; margin-top: 1.6rem; font-weight: 600; color: var(--blue); }
  @media (max-width: 900px) { .feature { grid-template-columns: 1fr; } }
  .story-teaser { display: grid; grid-template-columns: minmax(0, 0.9fr) minmax(0, 1.1fr); gap: clamp(1.5rem, 4vw, 3.5rem); align-items: center; background: var(--paper-2); border-radius: 28px; padding: clamp(1rem, 2vw, 1.4rem); text-decoration: none; }
  .story-teaser .im { border-radius: 20px; overflow: hidden; aspect-ratio: 4 / 3; }
  .story-teaser .im img { width: 100%; height: 100%; object-fit: cover; }
  .story-teaser h3 { font-size: clamp(1.4rem, 2.4vw, 2.1rem); line-height: 1.06; color: var(--blue); letter-spacing: -0.03em; margin-top: 0.5rem; }
  .story-teaser .go { display: inline-block; margin-top: 1.2rem; font-weight: 600; color: var(--blue); }
  @media (max-width: 760px) { .story-teaser { grid-template-columns: 1fr; } }
</style>"""

def fig_parts(v):
    m = re.match(r'^(\D*)([\d.,]+)(.*)$', v.strip())
    return (m.group(1), m.group(2), m.group(3)) if m else ('', v, '')

def figs_html(brojke):
    out = []
    for b in brojke[:3]:
        pre, num, post = fig_parts(b['v'])
        target = num.replace('.', '').replace(',', '.')
        # godine (2050.) i redni brojevi (1.) nisu količine: ne odbrojavaju se
        if re.fullmatch(r'\d{4}\.?', b['v'].strip()) or b['v'].strip().endswith('.'):
            out.append(f'<div data-reveal><b>{e(b["v"])}</b><span>{e(b["t"])}</span></div>'); continue
        out.append(f'<div data-reveal><b><span aria-hidden="true">{e(pre)}<span data-count="{e(target)}">{e(num)}</span>{e(post)}</span><span class="sr-only">{e(b["v"])}</span></b><span>{e(b["t"])}</span></div>')
    return '<div class="case-figs">' + ''.join(out) + '</div>'

JS_CASE = r"""
  /* priče: brojke odbrojavaju jednom kad uđu u kadar; fotografija se lagano pomiče */
  const counters = document.querySelectorAll('[data-count]');
  if (!reduced && 'IntersectionObserver' in window) {
    const io2 = new IntersectionObserver((es) => es.forEach((en) => {
      if (!en.isIntersecting) return; io2.unobserve(en.target);
      const el = en.target, to = parseFloat(el.dataset.count), txt = el.dataset.final, t0 = performance.now(), dur = 1400;
      const step = (t) => { const k = Math.min(1, (t - t0) / dur), v = to * (1 - Math.pow(1 - k, 3)); el.textContent = k < 1 ? Math.round(v).toLocaleString('hr-HR') : txt; if (k < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    }), { threshold: 0.3 });
    counters.forEach((c) => { c.dataset.final = c.textContent; c.textContent = '0'; io2.observe(c); });
  }
  const photo = document.querySelector('.case-photo img');
  if (photo && !reduced) subs.add(() => { const r = photo.parentElement.getBoundingClientRect(); if (r.bottom < 0 || r.top > innerHeight) return; const k = (r.top + r.height / 2 - innerHeight / 2) / innerHeight; photo.style.setProperty('--py', (k * -8).toFixed(2) + '%'); });
"""

def story_card(s, i=0):
    b = (s.get('brojke') or [{}])[0]
    fig = f'<span class="fig"><b>{e(b.get("v"))}</b><span>{e(b.get("t"))}</span></span>' if b.get('v') else ''
    img = f'<img src="img/{s["_img"]}" alt="{e(s["slika"].get("alt"))}" loading="lazy" />' if s.get('_img') else ''
    return f'<li data-reveal style="--i:{i % 3}"><a href="prica-{s["slug"]}.html"><span class="im">{img}{fig}</span><span class="k">{e(s.get("sektor"))}</span><h3>{e(s["naslov"])}</h3><p>{e(s.get("kratko"))}</p><span class="go">Pročitajte priču</span></a></li>'

def story_page(s):
    slug = s['slug']
    others = [x for x in stories if x['slug'] != slug][:3]
    hero_img = f'<div class="case-hero__img"><img src="img/{s["_img"]}" alt="{e(s["slika"].get("alt"))}" fetchpriority="high" /></div>' if s.get('_img') else ''
    parts = [f'''  <section class="case-hero">
    <div class="wrap case-hero__grid">
      <div>
        {P.crumbs([("Naslovnica", "index.html"), ("Priče iz prakse", "price-iz-prakse.html"), (s.get("sektor") or "Priča", None)])}
        <p class="eyebrow">Priča iz prakse · {e(s.get("sektor"))}</p>
        <h1>{e(s["naslov"])}</h1>
        <p class="who"><b>Naručitelj:</b> {e(s.get("naručitelj"))}</p>
      </div>
      {hero_img}
    </div>
  </section>''']
    iz = s.get('izazov') or {}
    parts.append(f'''  <section class="s" aria-labelledby="iz-h">
    <div class="wrap case-sec">
      <div data-reveal><p class="eyebrow">01</p><h2 id="iz-h">Izazov</h2></div>
      <div class="prose" data-reveal style="--i:1"><p class="sub">{e(iz.get("podnaslov"))}</p>{"".join(f"<p>{e(p)}</p>" for p in iz.get("odlomci") or [])}</div>
    </div>
  </section>''')
    if s.get('brojke'):
        parts.append(f'  <section class="s" aria-label="Ključne brojke" style="padding-top:0"><div class="wrap">{figs_html(s["brojke"])}</div></section>')
    rj = s.get('rjesenje') or {}
    ticks = ''.join(f'<li>{e(t)}</li>' for t in rj.get('natuknice') or [])
    parts.append(f'''  <section class="s" aria-labelledby="rj-h" style="padding-top:0">
    <div class="wrap case-sec">
      <div data-reveal><p class="eyebrow">02</p><h2 id="rj-h">Naše rješenje</h2></div>
      <div class="prose" data-reveal style="--i:1"><p class="sub">{e(rj.get("podnaslov"))}</p>{"".join(f"<p>{e(p)}</p>" for p in rj.get("odlomci") or [])}{f'<ul class="ticks">{ticks}</ul>' if ticks else ''}</div>
    </div>
  </section>''')
    if s.get('_extra'):
        fn, alt = s['_extra'][0]
        parts.append(f'  <section class="s" style="padding-top:0" aria-hidden="true"><div class="wrap"><div class="case-photo" data-reveal><img src="img/{fn}" alt="" loading="lazy" /></div></div></section>')
    rz = s.get('rezultati') or {}
    lis = ''.join(f'<li data-reveal><b>{e(n.get("istaknuto"))}</b> {e(n.get("tekst"))}</li>' for n in rz.get('natuknice') or [])
    parts.append(f'''  <section class="s" aria-labelledby="rz-h" style="padding-top:0">
    <div class="wrap case-sec">
      <div data-reveal><p class="eyebrow">03</p><h2 id="rz-h">Rezultati</h2></div>
      <div data-reveal style="--i:1"><p class="sub" style="margin:0 0 1.2rem;font-family:var(--mono);font-size:.74rem;letter-spacing:.14em;text-transform:uppercase;color:var(--blue)">{e(rz.get("podnaslov"))}</p><ul class="results">{lis}</ul></div>
    </div>
  </section>''')
    q = s.get('izjava')
    if q and q.get('tekst'):
        parts.append(f'''  <section class="s" style="padding-top:0" aria-label="Izjava naručitelja">
    <div class="wrap"><figure class="quote" data-reveal style="margin:0"><blockquote><p style="margin:0">{e(q["tekst"])}</p></blockquote><figcaption><b>{e(q.get("ime"))}</b>{e(q.get("funkcija"))}{f' · <a href="{e(q["izvor_url"])}" rel="noopener">izvor</a>' if q.get('izvor_url') else ''}</figcaption></figure></div>
  </section>''')
    svc = s.get('usluga') or ''
    target = f'{svc}.html' if (P.OUT / f'{svc}.html').exists() else ('usluge.html')
    parts.append(f'''  <section class="s" style="padding-top:0"><div class="wrap"><div class="easy" data-reveal><p>Suradnja s nama je jednostavna: javite nam što vaša općina, grad ili ustanova planira, a mi predložimo sljedeći korak.</p><div style="display:flex;gap:.6rem;flex-wrap:wrap"><a class="pill pill--green" href="#kontakt">Pošaljite upit <span class="arr" aria-hidden="true">→</span></a><a class="pill pill--line" href="{e(target)}" style="color:#fff">O usluzi</a></div></div></div></section>''')
    if others:
        parts.append(f'''  <section class="s" aria-labelledby="dr-h" style="padding-top:0">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Priče iz prakse</p><h2 id="dr-h">Još priča.</h2></div><a class="pill pill--line" href="price-iz-prakse.html" data-reveal style="--i:1">Sve priče <span class="arr" aria-hidden="true">→</span></a></div>
      <ul class="stories-grid">{"".join(story_card(x, i) for i, x in enumerate(others))}</ul>
    </div>
  </section>''')
    parts.append(P.contact(f'Upit: {s["naslov"][:60]}', 'Želite slično i <span class="g">kod vas</span>?', 'Javite nam se. Upit prosljeđujemo osobi koja vodi uslugu.'))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "headline": s['naslov'], "about": s.get('naručitelj'), "publisher": P.org(), "url": f'https://rea-sjever.hr/price-iz-prakse/{slug}/'},
        P.ld_crumbs([("Naslovnica", ""), ("Priče iz prakse", 'price-iz-prakse/'), (s['naslov'], f'price-iz-prakse/{slug}/')], slug)]}
    return P.page(f'price-iz-prakse/{slug}', f'{s["naslov"]} · REA Sjever', P.desc_of(s.get('kratko')), CASE_CSS + '\n'.join(parts), 'price', ld, JS_CASE)

def list_page():
    if not stories: return ''
    f, rest = stories[0], stories[1:]
    body = CASE_CSS + f'''  <section class="sub-hero">
    <div class="wrap">
      {P.crumbs([("Naslovnica", "index.html"), ("Priče iz prakse", None)])}
      <p class="eyebrow">Priče iz prakse</p>
      <h1>Stvarni rezultati sa stvarnim partnerima.</h1>
      <p class="lead">Kako smo s gradovima, općinama i ustanovama riješili konkretne izazove: od nabave energije do punionica u selima.</p>
    </div>
  </section>
  <section class="s" aria-labelledby="sve-h">
    <div class="wrap">
      <h2 class="sr-only" id="sve-h">Sve priče</h2>
      {feature_html(f)}
      <ul class="stories-grid">{"".join(story_card(x, i) for i, x in enumerate(rest))}</ul>
    </div>
  </section>
''' + P.contact('Upit', 'Imate sličan <span class="g">izazov</span>?', 'Javite nam se. Predložit ćemo kako ga zajedno riješiti.')
    ld = {"@context": "https://schema.org", "@graph": [{"@type": "CollectionPage", "name": "Priče iz prakse", "url": 'https://rea-sjever.hr/price-iz-prakse/', "about": P.org()}, P.ld_crumbs([("Naslovnica", ""), ("Priče iz prakse", 'price-iz-prakse/')], 'price')]}
    return P.page('price-iz-prakse', 'Priče iz prakse · REA Sjever', 'Stvarni rezultati REA Sjever s gradovima, općinama i ustanovama: izazov, rješenje, brojke i rezultati.', body, 'price', ld, JS_CASE)

def feature_html(s):
    figs = ''.join(f'<div><b>{e(b["v"])}</b><span>{e(b["t"])}</span></div>' for b in (s.get('brojke') or [])[:2])
    img = f'<span class="im"><img src="img/{s["_img"]}" alt="{e(s["slika"].get("alt"))}" loading="lazy" /></span>' if s.get('_img') else '<span></span>'
    return f'<a class="feature" href="prica-{s["slug"]}.html" data-reveal>{img}<span><span class="eyebrow" style="color:var(--green-ink)">Istaknuto · {e(s.get("sektor"))}</span><h3>{e(s["naslov"])}</h3><p>{e(s.get("kratko"))}</p><span class="mini-figs">{figs}</span><span class="go">Pročitajte priču →</span></span></a>'

def home_section():
    if not stories: return ''
    f, rest = stories[0], stories[1:4]
    return f'''  <!-- Priče iz prakse (po uzoru na case studies) -->
  <section class="s" id="price" aria-labelledby="price-h">
    <div class="wrap">
      <div class="s-head"><div data-reveal><p class="eyebrow">Priče iz prakse</p><h2 id="price-h">Stvarni rezultati sa stvarnim partnerima.</h2></div><a class="pill pill--line" href="price-iz-prakse.html" data-reveal style="--i:1">Sve priče ({len(stories)}) <span class="arr" aria-hidden="true">→</span></a></div>
      {feature_html(f)}
      <ul class="stories-grid">{"".join(story_card(x, i) for i, x in enumerate(rest))}</ul>
    </div>
  </section>
'''

def teaser_for(svc):
    s = next((x for x in stories if x.get('usluga') == svc), None)
    if not s: return ''
    img = f'<span class="im"><img src="img/{s["_img"]}" alt="" loading="lazy" /></span>' if s.get('_img') else '<span></span>'
    return f'''  <section class="s" aria-label="Priča iz prakse" style="padding-top:0"><div class="wrap"><a class="story-teaser" href="prica-{s["slug"]}.html" data-reveal>{img}<span><span class="eyebrow" style="color:var(--green-ink)">Priča iz prakse</span><h3>{e(s["naslov"])}</h3><span class="go">Pročitajte priču →</span></span></a></div></section>
'''

# ---------- sastavljanje ----------
if DIST.exists(): shutil.rmtree(DIST)
(DIST / 'img').mkdir(parents=True)
for f in P.OUT.glob('*.html'): shutil.copy(f, DIST / f.name)
for s in stories:
    (DIST / f'prica-{s["slug"]}.html').write_text(story_page(s), encoding='utf-8')
if stories: (DIST / 'price-iz-prakse.html').write_text(list_page(), encoding='utf-8')
for f in IMG.glob('*.jpg'): shutil.copy(f, DIST / 'img' / f.name)

NAV_ADD = '<li><a href="price-iz-prakse.html">Priče iz prakse</a></li>'
for f in DIST.glob('*.html'):
    t = f.read_text(encoding='utf-8'); t0 = t
    if not stories: break
    # izbornik: „Priče iz prakse” umjesto „Nabava energije” (nabava ostaje u Uslugama)
    t = re.sub(r'<li><a href="(#ojn|objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina\.html)"( aria-current="page")?>Nabava energije</a></li>',
               lambda m: '<li><a href="price-iz-prakse.html"' + (' aria-current="page"' if f.name.startswith(('price-', 'prica-')) else '') + '>Priče iz prakse</a></li>', t, count=1)
    t = t.replace('<span class="grp">Što nudimo</span>', '<span class="grp">Što nudimo</span>\n  <a href="price-iz-prakse.html">Priče iz prakse</a>', 1)
    if f.name in ('index.html', 'index-kkz.html'):
        i = t.find('  <!-- Iz prakse -->'); j = t.find('  <!-- Alati -->')
        if i > 0 and j > i: t = t[:i] + home_section() + t[j:]
        t = t.replace("const mini = document.querySelector('[data-mini]');", "const mini = document.querySelector('[data-mini]'); if (mini) {")
        t = re.sub(r"(const mb = mini\.getBBox\(\); mini\.setAttribute\('viewBox', `[^`]*`\);)", r"\1 }", t)
        t = t.replace('</head>', CASE_CSS + '\n</head>', 1)
    else:
        svc = f.stem
        tz = teaser_for(svc)
        if tz and '<section class="contact dark" id="kontakt"' in t and not f.name.startswith(('prica-', 'price-')):
            t = t.replace('  <section class="contact dark" id="kontakt"', tz + '  <section class="contact dark" id="kontakt"', 1)
            t = t.replace('</head>', CASE_CSS + '\n</head>', 1)
    if f.name.startswith(('prica-', 'price-')) and 'claude:search' not in t:
        t = re.sub(r'(</title>)', r'\1\n<meta name="claude:search" content="' + e(P.SEARCH) + '" />\n<meta name="robots" content="noindex, nofollow" />', t, count=1)
        t = t.replace('</body>', P.BADGE + '\n</body>', 1)
    if t != t0: f.write_text(t, encoding='utf-8')
print('dist:', len(list(DIST.glob('*.html'))), 'stranica ·', len(stories), 'priča ·', len(list((DIST / 'img').glob('*.jpg'))), 'slika')
