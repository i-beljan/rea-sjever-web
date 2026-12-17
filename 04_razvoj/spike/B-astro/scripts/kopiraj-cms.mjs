// Kopira Sveltia CMS iz npm paketa u public/admin/ (vlastito posluživanje, bez CDN-a treće strane).
import { cpSync, mkdirSync } from 'node:fs';
const izvor = new URL('../node_modules/@sveltia/cms/dist/', import.meta.url);
const cilj = new URL('../public/admin/', import.meta.url);
mkdirSync(cilj, { recursive: true });
cpSync(new URL('sveltia-cms.js', izvor), new URL('sveltia-cms.js', cilj));
cpSync(new URL('chunks/', izvor), new URL('chunks/', cilj), { recursive: true });
console.log('Sveltia CMS kopiran u public/admin/');
