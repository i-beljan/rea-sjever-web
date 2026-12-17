// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://rea-sjever.hr', // kanonska domena; spike se nigdje ne objavljuje
  trailingSlash: 'always',        // kao postojeća stranica (/vijesti/slug/) -> manje preusmjeravanja
  i18n: {
    locales: ['hr', 'en'],
    defaultLocale: 'hr',
    routing: { prefixDefaultLocale: false }, // HR bez prefiksa, EN pod /en/ (kao danas)
  },
  integrations: [
    sitemap({
      i18n: { defaultLocale: 'hr', locales: { hr: 'hr-HR', en: 'en-GB' } },
      filter: (url) => !url.includes('/admin/'),
    }),
  ],
  build: { inlineStylesheets: 'auto' },
});
