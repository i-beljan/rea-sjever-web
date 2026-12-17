import { getCollection, type CollectionEntry } from 'astro:content';

export type Jezik = 'hr' | 'en';
export const putanjaNovosti = { hr: '/vijesti/', en: '/en/news/' } as const;

export const jezikUnosa = (e: CollectionEntry<'novosti'>): Jezik => (e.id.startsWith('en/') ? 'en' : 'hr');
export const slugUnosa = (e: CollectionEntry<'novosti'>) => e.id.split('/')[1];
export const urlUnosa = (e: CollectionEntry<'novosti'>) => `${putanjaNovosti[jezikUnosa(e)]}${slugUnosa(e)}/`;

export async function novostiNa(jezik: Jezik) {
  const sve = await getCollection('novosti', (e) => !e.data.skica && jezikUnosa(e) === jezik);
  return sve.sort((a, b) => b.data.datum.valueOf() - a.data.datum.valueOf());
}

/** hreflang parovi preko kljuc_prijevoda */
export async function alternative(e: CollectionEntry<'novosti'>) {
  if (!e.data.kljuc_prijevoda) return [];
  const sve = await getCollection('novosti', (x) => x.data.kljuc_prijevoda === e.data.kljuc_prijevoda);
  return sve.map((x) => ({ jezik: jezikUnosa(x), url: urlUnosa(x) }));
}

export const datum = (d: Date, j: Jezik) =>
  new Intl.DateTimeFormat(j === 'hr' ? 'hr-HR' : 'en-GB', { day: 'numeric', month: 'long', year: 'numeric' }).format(d);
