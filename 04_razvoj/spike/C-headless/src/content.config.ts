// Polje jezik/prijevodi dolazi iz mu-plugina rea-sadrzaj.php (spike A), jer ih Polylang besplatni ne izlaže u REST-u.
// Opcija C: sadržaj ostaje u WordPressu (urednici rade u WP administraciji), Astro ga čita preko REST API-ja pri buildu.
import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';

const WP = process.env.WP_API ?? 'http://localhost:8881/wp-json/wp/v2';

const novosti = defineCollection({
  loader: {
    name: 'wordpress-rest',
    load: async ({ store, logger, parseData }) => {
      const r = await fetch(`${WP}/posts?per_page=100&_embed=wp:featuredmedia`);
      if (!r.ok) throw new Error(`WP REST ${r.status}`);
      const objave = await r.json();
      store.clear();
      for (const o of objave) {
        const data = await parseData({ id: o.slug, data: {
          naslov: o.title.rendered, datum: o.date_gmt + 'Z', link: o.link, jezik: o.jezik ?? 'hr', prijevodi: o.prijevodi ?? {},
          slika: o._embedded?.['wp:featuredmedia']?.[0]?.source_url ?? null,
        } });
        store.set({ id: o.slug, data, rendered: { html: o.content.rendered } });
      }
      logger.info(`Učitano ${objave.length} objava iz ${WP}`);
    },
  },
  schema: z.object({ naslov: z.string(), jezik: z.enum(['hr', 'en']), prijevodi: z.record(z.string(), z.number()), datum: z.coerce.date(), link: z.string().url(), slika: z.string().url().nullable() }),
});
export const collections = { novosti };
