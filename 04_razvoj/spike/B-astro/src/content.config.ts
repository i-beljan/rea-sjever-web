import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

// Novosti: jedna mapa po objavi (index.md + slike), jezik iz putanje: novosti/{hr|en}/{slug}/index.md
const novosti = defineCollection({
  loader: glob({ pattern: '*/*/index.md', base: './src/content/novosti' }),
  schema: ({ image }) => z.object({
    naslov: z.string().min(5),
    datum: z.coerce.date(),
    sazetak: z.string().max(400),
    slika: image().optional(),
    slika_alt: z.string().default(''),
    kategorije: z.array(z.string()).default([]),
    kljuc_prijevoda: z.string().optional(), // povezuje HR i EN inačicu
    stari_url: z.string().url().optional(),  // za 301 preusmjeravanja
    skica: z.boolean().default(false),
  }),
});

// Dokumenti (javna nabava, stručni, službeni): strukturirani zapis, PDF je poveznica ili datoteka u repozitoriju.
const dokumenti = defineCollection({
  loader: glob({ pattern: '*.yml', base: './src/content/dokumenti' }),
  schema: z.object({
    naslov: z.string(),
    skupina: z.enum(['javna-nabava', 'strucni', 'sluzbeni', 'pristup-informacijama']),
    vrsta: z.enum(['plan-nabave', 'pravilnik', 'registar-ugovora', 'odluka', 'izvjesce', 'ostalo']),
    godina: z.number().int().optional(),
    datum_objave: z.coerce.date().optional(),
    datoteka: z.string(),
    jezik: z.enum(['hr', 'en']).default('hr'),
  }),
});

export const collections = { novosti, dokumenti };
