// Probni uvoz s postojeće stranice (javni WP REST API) u Astro sadržajne kolekcije.
//   node scripts/uvoz-wp.mjs            -> čita ../_podaci/objave-5.json (već dohvaćeno)
//   node scripts/uvoz-wp.mjs --uzivo    -> dohvaća 5 najnovijih objava s rea-sjever.hr
// Također iz ../_podaci/javna-nabava.json izvlači popis dokumenata javne nabave (poveznice ostaju na postojeće PDF-ove).
import { mkdirSync, writeFileSync, readFileSync, existsSync } from 'node:fs';
import TurndownService from 'turndown';

const IZVOR = 'https://rea-sjever.hr';
const podaci = new URL('../../_podaci/', import.meta.url);
const sadrzaj = new URL('../src/content/', import.meta.url);
const uzivo = process.argv.includes('--uzivo');

const objave = uzivo
  ? await (await fetch(`${IZVOR}/wp-json/wp/v2/posts?per_page=5&_embed=wp:featuredmedia,wp:term`)).json()
  : JSON.parse(readFileSync(new URL('objave-5.json', podaci), 'utf8'));

const td = new TurndownService({ headingStyle: 'atx', bulletListMarker: '-', codeBlockStyle: 'fenced' });
td.keep(['iframe', 'figure', 'figcaption', 'table', 'thead', 'tbody', 'tr', 'th', 'td']); // tablice i ugradnje ostaju HTML
const dekodiraj = (s) => s.replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(+n)).replace(/&#8211;/g, '–')
  .replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&#039;|&#8217;/g, '’').replace(/&nbsp;/g, ' ').replace(/&hellip;/g, '…');
const yaml = (v) => JSON.stringify(v); // JSON string je valjan YAML skalar
const skrati = (s, n = 300) => (s.length <= n ? s : s.slice(0, s.lastIndexOf(' ', n)).replace(/[,;:.\s]+$/, '') + '…');

// Prijevodni parovi: REST ih ne izlaže (Polylang). Ključ zajednički za HR i EN; ovdje ručno za jedan par.
const kljucPrijevoda = { 13029: 'redesign-zavrsna-konferencija', 13036: 'redesign-zavrsna-konferencija' };
const izvjestaj = [];

for (const o of objave) {
  const jezik = o.link.includes('/en/') ? 'en' : 'hr';
  const mapa = new URL(`novosti/${jezik}/${o.slug}/`, sadrzaj);
  mkdirSync(mapa, { recursive: true });
  let slika = null, slikaAlt = '';
  const m = o._embedded?.['wp:featuredmedia']?.[0];
  if (m?.source_url) {
    const ime = 'naslovna' + m.source_url.slice(m.source_url.lastIndexOf('.')).toLowerCase();
    if (!existsSync(new URL(ime, mapa))) {
      const r = await fetch(m.source_url);
      if (r.ok) writeFileSync(new URL(ime, mapa), Buffer.from(await r.arrayBuffer()));
    }
    slika = `./${ime}`; slikaAlt = m.alt_text || '';
  }
  const kategorije = (o._embedded?.['wp:term']?.[0] ?? []).map((t) => dekodiraj(t.name));
  const md = td.turndown(o.content.rendered);
  const fm = [
    '---',
    `naslov: ${yaml(dekodiraj(o.title.rendered))}`,
    `datum: ${o.date_gmt}Z`,
    `sazetak: ${yaml(skrati(dekodiraj(o.excerpt.rendered.replace(/<[^>]+>/g, '').trim()).replace(/\s*\[…\]$/, '').replace(/…$/, '')))}`,
    slika ? `slika: ${yaml(slika)}` : null,
    slika ? `slika_alt: ${yaml(slikaAlt)}` : null,
    `kategorije: ${yaml(kategorije)}`,
    kljucPrijevoda[o.id] ? `kljuc_prijevoda: ${yaml(kljucPrijevoda[o.id])}` : null,
    `stari_url: ${yaml(o.link)}`,
    '---', '',
  ].filter((r) => r !== null).join('\n');
  writeFileSync(new URL('index.md', mapa), fm + md + '\n');
  izvjestaj.push({ id: o.id, jezik, slug: o.slug, slika: !!slika, alt: !!slikaAlt, md_znakova: md.length,
    html_ostaci: (md.match(/<(?!\/?(iframe|figure|figcaption|table|thead|tbody|tr|th|td)\b)[a-z]+/g) || []).length,
    slike_u_tekstu_s_postojece_stranice: (md.match(/rea-sjever\.hr\/wp-content\/uploads/g) || []).length });
}

// Dokumenti javne nabave iz postojeće stranice /javna-nabava/ (samo zapisi, PDF-ovi se ne preuzimaju).
const jn = JSON.parse(readFileSync(new URL('javna-nabava.json', podaci), 'utf8'))[0].content.rendered;
const docMapa = new URL('dokumenti/', sadrzaj); mkdirSync(docMapa, { recursive: true });
let n = 0;
for (const [, href, tekst] of jn.matchAll(/<a[^>]+href="([^"]+\.pdf)"[^>]*>([\s\S]*?)<\/a>/gi)) {
  const naslov = dekodiraj(tekst.replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim());
  const godina = +(naslov.match(/20\d\d/)?.[0] ?? 0) || null;
  const vrsta = /^Plan nabave/i.test(naslov) ? 'plan-nabave' : /Pravilnik/i.test(naslov) ? 'pravilnik' : /Registar/i.test(naslov) ? 'registar-ugovora' : 'ostalo';
  const slug = naslov.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  const datoteka = href.startsWith('http') ? href : IZVOR + href;
  writeFileSync(new URL(`${slug}.yml`, docMapa), [
    `naslov: ${yaml(naslov)}`, `skupina: javna-nabava`, `vrsta: ${vrsta}`, godina ? `godina: ${godina}` : null,
    `datoteka: ${yaml(datoteka)}`, `jezik: hr`, '',
  ].filter(Boolean).join('\n'));
  n++;
}
writeFileSync(new URL('../../_podaci/uvoz-astro-izvjestaj.json', import.meta.url), JSON.stringify({ objave: izvjestaj, dokumenti_javne_nabave: n }, null, 1));
console.table(izvjestaj); console.log(`Dokumenti javne nabave: ${n}`);
