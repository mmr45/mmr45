import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { NOMS_SAAS, renderLive } from '../lib/cartes.js';
import { renderVues } from '../lib/rendu.js';
import { SITES } from '../lib/live.js';

test('chaque SaaS a sa carte projet, avec police et capture insérées', async () => {
  assert.deepEqual(Object.keys(NOMS_SAAS), Object.keys(SITES));
  const { default: handler } = await import('../api/img.js');
  const original = globalThis.fetch;
  globalThis.fetch = async (url) => new Response(await readFile(new URL(`..${new URL(url).pathname}`, import.meta.url)));
  try {
    for (const cle of Object.keys(SITES)) for (const lang of ['fr', 'en']) {
      let corps;
      const res = { setHeader() {}, status(n) { assert.equal(n, 200, cle); return this; }, send(s) { corps = s; } };
      await handler({ query: { n: `projet-${cle}.svg`, apercu: 'cosmos', mode: 'dark', lang }, headers: { host: 'preview.example.test' } }, res);
      assert.ok(corps.includes('data:font/woff2;base64,') && corps.includes('data:image/jpeg;base64,'), cle);
      assert.ok(!/__(POLICE|CAPTURE)/.test(corps), cle);
    }
  } finally { globalThis.fetch = original; }
});

test('la carte En direct montre tous les SaaS, même sans historique', () => {
  const svg = renderLive({}, 'dark');
  for (const nom of Object.values(NOMS_SAAS)) assert.ok(svg.includes(nom), nom);
});

test('sans animation, le compteur affiche déjà le bon chiffre', () => {
  const etat = { jours: {}, theme: {}, dernieres: [], record: { n: 0 } };
  const svg = renderVues({ etat, numero: 42, aujourdhui: '2026-12-28' }, 'dark');
  assert.deepEqual([...svg.matchAll(/class="od" style="transform:translateY\(-(\d+)px\)/g)].map((m) => Number(m[1]) / 104), [4, 2]);
});
